"""Tests for the detection and OCR evaluation harness.

Three layers:
- pure arithmetic in `core.evaluation`,
- the end-to-end runner against the synthetic labelled set with deliberate faults,
- the ground-truth isolation guard: the pipeline never sees a label.
"""

from __future__ import annotations

from pathlib import Path

import pytest
import yaml

from platewatch.contracts import BoundingBox, PlateRecord
from platewatch.core.evaluation import (
    DEFAULT_IOU,
    EvalManifest,
    LabelledImage,
    LabelledPlate,
    character_error_rate,
    detection_metrics,
    edit_distance,
    iou,
    match_boxes,
    reading_metrics,
    review_flag_metrics,
)
from platewatch.core.store import PlateStore
from platewatch.evaluation import (
    _evaluate_image,
    evaluate,
    load_manifest,
    manifest_from_filenames,
)
from platewatch.pipeline import PlatePipeline

from .evaluation_fixtures import GOOD_BOX, build_eval_set  # type: ignore[import-not-found]

# --- pure metrics -----------------------------------------------------------------------


def _box(x0: int, y0: int, x1: int, y1: int) -> BoundingBox:
    return BoundingBox(x_min=x0, y_min=y0, x_max=x1, y_max=y1)


def test_iou_identical_boxes_is_one():
    assert iou(_box(0, 0, 10, 10), _box(0, 0, 10, 10)) == 1.0


def test_iou_disjoint_boxes_is_zero():
    assert iou(_box(0, 0, 10, 10), _box(20, 20, 30, 30)) == 0.0


def test_iou_touching_edges_is_zero():
    # Share a line, not an area.
    assert iou(_box(0, 0, 10, 10), _box(10, 0, 20, 10)) == 0.0


def test_iou_known_overlap():
    # Overlap is a 5x5 square, union is 10*10 + 10*10 - 25 = 175.
    assert iou(_box(0, 0, 10, 10), _box(5, 5, 15, 15)) == round(25 / 175, 4)


def test_match_boxes_is_greedy_on_highest_iou():
    predicted = [_box(0, 0, 10, 10), _box(0, 0, 9, 9)]
    labelled = [_box(0, 0, 10, 10)]
    matches, fp, fn = match_boxes(predicted, labelled, threshold=DEFAULT_IOU)
    # Perfect match wins; the slightly-smaller box is a false positive.
    assert matches == [(0, 0, 1.0)]
    assert fp == [1] and fn == []


def test_match_boxes_below_threshold_is_unmatched():
    predicted = [_box(0, 0, 10, 10)]
    labelled = [_box(8, 8, 20, 20)]
    matches, fp, fn = match_boxes(predicted, labelled, threshold=0.5)
    assert matches == [] and fp == [0] and fn == [0]


def test_edit_distance_and_cer_handle_edges():
    assert edit_distance("", "") == 0
    assert edit_distance("abc", "abc") == 0
    assert edit_distance("abc", "abd") == 1
    assert edit_distance("abc", "") == 3
    assert character_error_rate("", "") == 0.0
    assert character_error_rate("x", "") == 1.0  # prediction with empty truth is fully wrong
    assert character_error_rate("abcd", "abce") == 0.25


def test_detection_metrics_with_no_data_reports_none_not_zero():
    """A metric with no denominator must be None: nothing was measured."""
    m = detection_metrics(0, 0, 0, [])
    assert m.precision is None and m.recall is None and m.f1 is None
    assert m.mean_iou_of_matches is None


def test_detection_metrics_arithmetic():
    m = detection_metrics(3, 1, 2, [0.9, 0.8, 0.7])
    assert m.precision == round(3 / 4, 4)
    assert m.recall == round(3 / 5, 4)
    assert m.f1 == round(2 * (3 / 4) * (3 / 5) / ((3 / 4) + (3 / 5)), 4)
    assert m.mean_iou_of_matches == round((0.9 + 0.8 + 0.7) / 3, 4)


def test_reading_metrics_with_no_pairs_is_none():
    m = reading_metrics([])
    assert m.evaluated == 0 and m.exact_rate is None and m.mean_cer is None


def test_reading_metrics_counts_exact_and_cer():
    m = reading_metrics([("ABC1234", "ABC1234"), ("XYZI234", "XYZ1234")])
    assert m.exact == 1 and m.exact_rate == 0.5
    assert m.mean_cer == round((0 + 1 / 7) / 2, 4)


def test_review_flag_metrics_measure_useful_signal():
    # flagged & wrong, flagged & right, unflagged & wrong, unflagged & right
    flags = [(True, True), (True, False), (False, True), (False, False)]
    m = review_flag_metrics(flags)
    assert m.flagged == 2 and m.errors == 2 and m.flagged_and_wrong == 1
    assert m.precision == 0.5 and m.recall == 0.5


def test_review_flag_metrics_with_nothing_flagged_or_wrong():
    m = review_flag_metrics([(False, False), (False, False)])
    assert m.precision is None and m.recall is None


# --- end-to-end against the synthetic set ------------------------------------------------


def test_report_captures_every_planted_fault(tmp_path: Path):
    """Each kind of fault the fixture plants must appear in the report, not be averaged away."""
    manifest, vision = build_eval_set(tmp_path)
    with PlateStore() as store:
        report = evaluate(PlatePipeline(vision, vision, store), store, manifest, tmp_path, "mock")

    # Six images; four have a labelled box.  With IoU threshold 0.5:
    #   perfect:     prediction and label match -> TP
    #   ocr-slip:    prediction and label match -> TP (reading is a separate concern)
    #   miss:        label with no prediction -> FN
    #   bad-box:     label and prediction both present but IoU below 0.5 -> FN AND FP
    #   false-alarm: prediction with no label  -> FP
    #   empty:       nothing labelled, nothing predicted -> no contribution
    assert report.detection.true_positives == 2
    assert report.detection.false_positives == 2
    assert report.detection.false_negatives == 2
    assert report.detection.labelled == 4
    assert report.detection.predicted == 4
    assert report.detection.precision == 0.5
    assert report.detection.recall == 0.5
    assert report.detection.f1 == 0.5
    assert report.detection.mean_iou_of_matches == 1.0

    # Reading is scored only over matched predictions:
    #   perfect -> exact      ocr-slip -> wrong (1 vs I)
    assert report.reading.evaluated == 2
    assert report.reading.exact == 1
    assert report.reading.exact_rate == 0.5

    # ocr-slip has low ocr_conf (0.45), so it should be flagged AND wrong.
    assert report.review_flags.flagged_and_wrong == 1
    assert report.review_flags.precision == 1.0
    assert report.review_flags.recall == 1.0

    # Agent search tool finds ABC1234; the scripted backend also writes the false-alarm plate
    # into the store, which the fuzzy embedder happens to rank near PQR4321. Just assert the
    # one certain hit, since the rest depends on hashing-embedder details.
    assert report.search_recall_at_k is not None
    assert report.search_recall_at_k >= round(1 / 4, 4)

    assert report.images == 6 and report.images_failed == 0


def test_a_missing_image_is_a_failure_not_a_crash(tmp_path: Path):
    manifest, vision = build_eval_set(tmp_path)
    # Remove one file after building the manifest.
    (tmp_path / "perfect.png").unlink()
    with PlateStore() as store:
        report = evaluate(PlatePipeline(vision, vision, store), store, manifest, tmp_path, "mock")
    assert report.images_failed == 1
    assert any("perfect.png" in f for f in report.failures)


def test_text_only_manifest_scores_reading_not_detection(tmp_path: Path):
    """Filename-labelled photo sets have no boxes; detection metrics stay empty."""
    manifest, vision = build_eval_set(tmp_path)
    # Strip boxes to simulate a filename-labelled set.
    text_only = EvalManifest(
        name="text-only",
        images=tuple(
            LabelledImage(
                file=img.file, plates=tuple(LabelledPlate(text=p.text) for p in img.plates)
            )
            for img in manifest.images
        ),
    )
    with PlateStore() as store:
        report = evaluate(PlatePipeline(vision, vision, store), store, text_only, tmp_path, "mock")
    # No labelled plate carries a box, so detection has no TPs or FNs; the one unlabelled
    # false-alarm image still produces an FP, which is what the metric should report.
    assert report.detection.true_positives == 0
    assert report.detection.false_negatives == 0
    assert report.detection.false_positives == 1
    # Three labelled images had predictions on this image: perfect (exact), ocr-slip (wrong),
    # bad-box (exact: text-only cannot see the box is in the wrong place).
    assert report.reading.evaluated == 3
    assert report.reading.exact == 2
    assert "detection metrics are empty" in " ".join(report.notes)


# --- ground-truth isolation guard (required by eval-dataset skill) ----------------------


def test_pipeline_never_receives_labels(tmp_path: Path, monkeypatch):
    """The pipeline's inputs must be a path and a source name; nothing from the manifest leaks."""
    manifest, vision = build_eval_set(tmp_path)
    label_strings = {p.text for img in manifest.images for p in img.plates}
    label_strings |= {str(p.box) for img in manifest.images for p in img.plates if p.box}

    received: list[tuple[tuple, dict]] = []
    original = PlatePipeline.process_file

    def spy(self, path, source):
        received.append(((path, source), {}))
        return original(self, path, source)

    monkeypatch.setattr(PlatePipeline, "process_file", spy)

    with PlateStore() as store:
        evaluate(PlatePipeline(vision, vision, store), store, manifest, tmp_path, "mock")

    assert received, "the pipeline must be called"
    for args, _ in received:
        for a in args:
            as_str = repr(a)
            for label in label_strings:
                assert label not in as_str, f"label {label!r} leaked into {as_str!r}"


# --- IO helpers --------------------------------------------------------------------------


def test_load_manifest_parses_yaml(tmp_path: Path):
    doc = {
        "name": "tiny",
        "images": [{"file": "a.png", "plates": [{"text": "AB12", "box": [0, 0, 10, 10]}]}],
    }
    path = tmp_path / "m.yaml"
    path.write_text(yaml.safe_dump(doc))
    m = load_manifest(path)
    assert m.name == "tiny" and m.images[0].plates[0].text == "AB12"


def test_manifest_from_filenames_handles_duplicates(tmp_path: Path):
    """`ABC1234_2.jpg` carries the same label as `ABC1234.jpg`."""
    for name in ("ABC1234.jpg", "ABC1234_2.jpg", "notes.txt"):
        (tmp_path / name).touch()
    m = manifest_from_filenames(tmp_path)
    labels = [img.plates[0].text for img in m.images]
    # Two images, same plate; txt file skipped.
    assert labels == ["ABC1234", "ABC1234"]


def test_internal_evaluate_image_empty_predictions_text_only():
    """One labelled plate, no predictions: still counted as a text-only image."""
    img = LabelledImage(file="x.png", plates=(LabelledPlate(text="ABC"),))
    tp, fp, fn, ious, pairs, _flags, found = _evaluate_image(img, [], DEFAULT_IOU)
    assert (tp, fp, fn) == (0, 0, 0) and ious == [] and pairs == [] and not found


def test_internal_evaluate_image_with_no_label_and_a_prediction():
    """False alarm case: the image is unlabelled, the pipeline produces one plate."""
    img = LabelledImage(file="x.png", plates=())
    pred = PlateRecord(
        id="p1",
        image_sha256="s",
        source="x.png",
        box=GOOD_BOX,
        raw_text="ZZZ",
        plate_text="ZZZ",
        detection_confidence=0.5,
        ocr_confidence=0.9,
        confidence=0.45,
        tags=[],
    )
    tp, fp, fn, _ious, pairs, _flags, found = _evaluate_image(img, [pred], DEFAULT_IOU)
    assert tp == 0 and fp == 1 and fn == 0 and not pairs and not found


def test_bad_manifest_fails_loudly(tmp_path: Path):
    from pydantic import ValidationError

    path = tmp_path / "bad.yaml"
    path.write_text("name: ''\nimages: [{file: 'x.png', plates: [{text: ''}]}]\n")
    with pytest.raises(ValidationError):
        load_manifest(path)
