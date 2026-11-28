"""Runner that drives the pipeline over a labelled set and produces an `EvalReport`.

Boundary layer: reads a YAML manifest, calls `PlatePipeline`, matches predictions to labels, hands
the numbers to `core/evaluation.py` and writes the report. `core/` stays I/O-free.

Ground-truth isolation: the manifest is read here and in the CLI. It is never passed to the
pipeline or the agent, and the pipeline sees only image bytes. A test enforces this.
"""

from __future__ import annotations

from collections.abc import Iterable
from pathlib import Path

import yaml

from platewatch.contracts import PlateRecord
from platewatch.core.evaluation import (
    DEFAULT_IOU,
    EvalManifest,
    EvalReport,
    LabelledImage,
    LabelledPlate,
    detection_metrics,
    match_boxes,
    reading_metrics,
    review_flag_metrics,
)
from platewatch.core.store import PlateStore
from platewatch.core.text import normalize_plate
from platewatch.pipeline import IMAGE_SUFFIXES, PlatePipeline

NEEDS_REVIEW = "needs-review"


def load_manifest(path: Path) -> EvalManifest:
    """Parse a YAML manifest. Fails loudly on anything the schema does not accept."""
    data = yaml.safe_load(Path(path).read_text()) or {}
    return EvalManifest.model_validate(data)


def manifest_from_filenames(root: Path, name: str = "filename-labelled") -> EvalManifest:
    """Build a text-only manifest from a folder whose files are named after their plate."""
    import re

    images = []
    for p in sorted(root.iterdir()):
        if not p.is_file() or p.suffix.lower() not in IMAGE_SUFFIXES:
            continue
        stem = re.sub(r"_\d+$", "", p.stem)
        images.append(
            LabelledImage(
                file=p.name,
                plates=(LabelledPlate(text=normalize_plate(stem)),),
            )
        )
    return EvalManifest(name=name, images=tuple(images))


def _image_dir(manifest_path: Path, manifest: EvalManifest, override: Path | None) -> Path:
    """Where the manifest's `file` entries live."""
    if override is not None:
        return override
    sibling = manifest_path.parent / manifest.name
    return sibling if sibling.is_dir() else manifest_path.parent


def _evaluate_image(
    labelled: LabelledImage,
    predictions: list[PlateRecord],
    iou_threshold: float,
) -> tuple[int, int, int, list[float], list[tuple[str, str]], list[tuple[bool, bool]], bool]:
    """Score one image. Returns per-image detection counts, matched IoUs, text pairs, review
    flags, and whether any labelled plate's text was correctly read from this image."""
    boxes_labelled = [p.box for p in labelled.plates]
    text_only = all(b is None for b in boxes_labelled) and bool(boxes_labelled)

    text_pairs: list[tuple[str, str]] = []
    review_flags: list[tuple[bool, bool]] = []

    if text_only:
        # Can't match on boxes: compare each prediction to each labelled text and keep the best.
        truths = [lp.text for lp in labelled.plates]
        used_truth: set[int] = set()
        for pred in predictions:
            paired = -1
            for ti, truth in enumerate(truths):
                if ti in used_truth:
                    continue
                if pred.plate_text == truth:
                    paired = ti
                    break
            if paired == -1:
                # Keep the first unused truth to score the reading as wrong, if any remain.
                for ti in range(len(truths)):
                    if ti not in used_truth:
                        paired = ti
                        break
            if paired == -1:
                continue
            used_truth.add(paired)
            text_pairs.append((pred.plate_text, truths[paired]))
            review_flags.append((NEEDS_REVIEW in pred.tags, pred.plate_text != truths[paired]))
        plate_found = any(p == t for p, t in text_pairs)
        # Detection counts stay zero: we did not measure boxes on this image.
        return 0, 0, 0, [], text_pairs, review_flags, plate_found

    labelled_boxes = [p.box for p in labelled.plates if p.box is not None]
    labelled_with_box = [p for p in labelled.plates if p.box is not None]
    predicted_boxes = [r.box for r in predictions]
    matches, false_positives, false_negatives = match_boxes(
        predicted_boxes, labelled_boxes, iou_threshold
    )
    matched_ious = [score for _, _, score in matches]
    plate_found = False
    for pred_i, label_i, _ in matches:
        pred = predictions[pred_i]
        truth = labelled_with_box[label_i].text
        text_pairs.append((pred.plate_text, truth))
        review_flags.append((NEEDS_REVIEW in pred.tags, pred.plate_text != truth))
        if pred.plate_text == truth:
            plate_found = True
    return (
        len(matches),
        len(false_positives),
        len(false_negatives),
        matched_ious,
        text_pairs,
        review_flags,
        plate_found,
    )


def evaluate(
    pipeline: PlatePipeline,
    store: PlateStore,
    manifest: EvalManifest,
    image_dir: Path,
    backend: str,
    *,
    iou_threshold: float = DEFAULT_IOU,
    search_k: int = 3,
) -> EvalReport:
    """Run the pipeline over the manifest's images and score what came out.

    The manifest is read here only. `pipeline.process_file` gets a path and a source name, never
    a label.
    """
    tp = fp = fn = 0
    matched_ious: list[float] = []
    text_pairs: list[tuple[str, str]] = []
    review_flags: list[tuple[bool, bool]] = []
    failures: list[str] = []
    images_failed = 0
    labelled_found = 0
    labelled_text_count = 0
    searched = 0
    search_hits = 0

    for labelled in manifest.images:
        path = image_dir / labelled.file
        predictions: list[PlateRecord] = []
        if not path.exists():
            images_failed += 1
            failures.append(f"{labelled.file}: missing")
        else:
            try:
                predictions = pipeline.process_file(path, labelled.file)
            except Exception as exc:
                images_failed += 1
                failures.append(f"{labelled.file}: {type(exc).__name__}: {exc}")
                predictions = []
            for rec in predictions:
                store.add(rec)
        (
            img_tp,
            img_fp,
            img_fn,
            img_ious,
            img_pairs,
            img_flags,
            img_found,
        ) = _evaluate_image(labelled, predictions, iou_threshold)
        tp += img_tp
        fp += img_fp
        fn += img_fn
        matched_ious.extend(img_ious)
        text_pairs.extend(img_pairs)
        review_flags.extend(img_flags)
        labelled_found += img_found
        labelled_text_count += 1 if labelled.plates else 0
        # End-to-end search: can the agent's primary tool find each labelled plate by text?
        for plate in labelled.plates:
            searched += 1
            hits = store.search(plate.text, limit=search_k)
            if any(h.plate_text == plate.text for h in hits):
                search_hits += 1

    detection = detection_metrics(tp, fp, fn, matched_ious, iou_threshold)
    reading = reading_metrics(text_pairs)
    review = review_flag_metrics(review_flags)

    plate_found_rate = (
        round(labelled_found / labelled_text_count, 4) if labelled_text_count else None
    )
    search_recall = round(search_hits / searched, 4) if searched else None

    return EvalReport(
        manifest=manifest.name,
        backend=backend,
        images=len(manifest.images),
        images_failed=images_failed,
        labelled_plates=manifest.labelled_plate_count,
        detection=detection,
        reading=reading,
        review_flags=review,
        plate_found_rate=plate_found_rate,
        search_recall_at_k=search_recall,
        search_k=search_k,
        failures=tuple(failures[:20]),
        notes=tuple(_notes(detection, reading, manifest)),
    )


def _notes(detection, reading, manifest: EvalManifest) -> Iterable[str]:
    """Plain-language notes that say what the numbers do and do not cover."""
    text_only = all(p.box is None for img in manifest.images for p in img.plates)
    if text_only:
        yield "detection metrics are empty: the manifest has no labelled boxes"
    if detection.labelled == 0 and not text_only:
        yield "no labelled boxes in this manifest"
    if reading.evaluated == 0:
        yield "no readings were scored"
