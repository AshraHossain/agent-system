"""Detection and OCR metrics over a labelled set: pure functions and frozen contracts.

Framework-free and I/O-free, so the arithmetic can be tested on its own. The runner that drives
the pipeline lives in `platewatch/evaluation.py`.

Detection and reading are scored **separately**. A correct plate text over a badly localised box
is luck, and a wrong text over a perfect box is a reading fault; they need different fixes, so a
single end-to-end number would hide which one to make. Rates whose denominator is zero are
reported as `None` rather than 0.0 or 1.0: nothing was measured, and saying otherwise invents a
result.
"""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field, field_validator

from platewatch.contracts import BoundingBox

DEFAULT_IOU = 0.5


class LabelledPlate(BaseModel):
    """One plate a human says is in an image. `box` is optional: filename-labelled photo sets
    give the text only, and detection metrics are then simply not measured."""

    model_config = ConfigDict(frozen=True)

    text: str = Field(min_length=1, max_length=32)
    box: BoundingBox | None = None

    @field_validator("box", mode="before")
    @classmethod
    def _box_from_list(cls, value):
        """Accept `[x0, y0, x1, y1]` from YAML, as well as the mapping or BoundingBox forms."""
        if isinstance(value, list | tuple) and len(value) == 4:
            x0, y0, x1, y1 = value
            return {"x_min": x0, "y_min": y0, "x_max": x1, "y_max": y1}
        return value


class LabelledImage(BaseModel):
    model_config = ConfigDict(frozen=True)

    file: str = Field(min_length=1, max_length=256)
    plates: tuple[LabelledPlate, ...] = ()


class EvalManifest(BaseModel):
    """A labelled set. Read only by the evaluation code, never by the pipeline or the agent."""

    model_config = ConfigDict(frozen=True)

    name: str = Field(min_length=1, max_length=128)
    notes: str = Field(default="", max_length=1024)
    images: tuple[LabelledImage, ...] = ()

    @property
    def labelled_plate_count(self) -> int:
        return sum(len(i.plates) for i in self.images)


class DetectionMetrics(BaseModel):
    """Box-level quality at a fixed IoU threshold, over images whose labels carry boxes."""

    model_config = ConfigDict(frozen=True)

    iou_threshold: float
    labelled: int
    predicted: int
    true_positives: int
    false_positives: int
    false_negatives: int
    precision: float | None = None
    recall: float | None = None
    f1: float | None = None
    mean_iou_of_matches: float | None = None


class ReadingMetrics(BaseModel):
    """Text quality over detections that matched a labelled plate (or text-only labels)."""

    model_config = ConfigDict(frozen=True)

    evaluated: int
    exact: int
    exact_rate: float | None = None
    mean_cer: float | None = None


class ReviewFlagMetrics(BaseModel):
    """Whether `needs-review` is a useful error signal: did it fire on the wrong readings?"""

    model_config = ConfigDict(frozen=True)

    flagged: int
    errors: int
    flagged_and_wrong: int
    precision: float | None = Field(default=None, description="flagged readings that were wrong")
    recall: float | None = Field(default=None, description="wrong readings that were flagged")


class EvalReport(BaseModel):
    model_config = ConfigDict(frozen=True)

    manifest: str
    backend: str
    images: int
    images_failed: int
    labelled_plates: int
    detection: DetectionMetrics
    reading: ReadingMetrics
    review_flags: ReviewFlagMetrics
    plate_found_rate: float | None = Field(
        default=None, description="labelled plates whose text was read from their own image"
    )
    search_recall_at_k: float | None = None
    search_k: int = 3
    failures: tuple[str, ...] = ()
    notes: tuple[str, ...] = ()


def _rate(numerator: int, denominator: int) -> float | None:
    """A rate, or None when nothing was measured. Never a stand-in zero or one."""
    return round(numerator / denominator, 4) if denominator else None


def iou(a: BoundingBox, b: BoundingBox) -> float:
    """Intersection over union of two boxes; 0.0 when they do not overlap."""
    x0, y0 = max(a.x_min, b.x_min), max(a.y_min, b.y_min)
    x1, y1 = min(a.x_max, b.x_max), min(a.y_max, b.y_max)
    if x1 <= x0 or y1 <= y0:
        return 0.0
    overlap = (x1 - x0) * (y1 - y0)
    area_a = (a.x_max - a.x_min) * (a.y_max - a.y_min)
    area_b = (b.x_max - b.x_min) * (b.y_max - b.y_min)
    return round(overlap / (area_a + area_b - overlap), 4)


def match_boxes(
    predicted: list[BoundingBox], labelled: list[BoundingBox], threshold: float = DEFAULT_IOU
) -> tuple[list[tuple[int, int, float]], list[int], list[int]]:
    """Greedily pair boxes by descending IoU.

    Returns the matches as `(predicted index, labelled index, iou)`, then the unmatched predicted
    indices (false positives) and unmatched labelled indices (false negatives). Greedy on highest
    IoU first, so each box is used once and the pairing does not depend on input order.
    """
    candidates = sorted(
        (
            (iou(p, label), pi, li)
            for pi, p in enumerate(predicted)
            for li, label in enumerate(labelled)
        ),
        key=lambda c: (-c[0], c[1], c[2]),
    )
    matches: list[tuple[int, int, float]] = []
    used_pred: set[int] = set()
    used_label: set[int] = set()
    for score, pi, li in candidates:
        if score < threshold or pi in used_pred or li in used_label:
            continue
        matches.append((pi, li, score))
        used_pred.add(pi)
        used_label.add(li)
    unmatched_pred = [i for i in range(len(predicted)) if i not in used_pred]
    unmatched_label = [i for i in range(len(labelled)) if i not in used_label]
    return matches, unmatched_pred, unmatched_label


def edit_distance(a: str, b: str) -> int:
    """Levenshtein distance. Plates are short, so the simple O(len(a)*len(b)) table is fine."""
    if a == b:
        return 0
    if not a or not b:
        return len(a) or len(b)
    previous = list(range(len(b) + 1))
    for i, ca in enumerate(a, start=1):
        current = [i]
        for j, cb in enumerate(b, start=1):
            current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (ca != cb)))
        previous = current
    return previous[-1]


def character_error_rate(predicted: str, truth: str) -> float:
    """Edit distance normalised by the truth's length; 0.0 when both are empty."""
    if not truth:
        return 0.0 if not predicted else 1.0
    return round(edit_distance(predicted, truth) / len(truth), 4)


def detection_metrics(
    true_positives: int,
    false_positives: int,
    false_negatives: int,
    matched_ious: list[float],
    iou_threshold: float = DEFAULT_IOU,
) -> DetectionMetrics:
    predicted = true_positives + false_positives
    labelled = true_positives + false_negatives
    precision = _rate(true_positives, predicted)
    recall = _rate(true_positives, labelled)
    f1 = (
        round(2 * precision * recall / (precision + recall), 4)
        if precision and recall
        else (0.0 if precision is not None and recall is not None else None)
    )
    return DetectionMetrics(
        iou_threshold=iou_threshold,
        labelled=labelled,
        predicted=predicted,
        true_positives=true_positives,
        false_positives=false_positives,
        false_negatives=false_negatives,
        precision=precision,
        recall=recall,
        f1=f1,
        mean_iou_of_matches=(
            round(sum(matched_ious) / len(matched_ious), 4) if matched_ious else None
        ),
    )


def reading_metrics(pairs: list[tuple[str, str]]) -> ReadingMetrics:
    """`pairs` are (predicted text, truth text), both already normalised."""
    exact = sum(p == t for p, t in pairs)
    cers = [character_error_rate(p, t) for p, t in pairs]
    return ReadingMetrics(
        evaluated=len(pairs),
        exact=exact,
        exact_rate=_rate(exact, len(pairs)),
        mean_cer=round(sum(cers) / len(cers), 4) if cers else None,
    )


def review_flag_metrics(flags: list[tuple[bool, bool]]) -> ReviewFlagMetrics:
    """`flags` are (needs-review was set, the reading was wrong) per evaluated reading."""
    flagged = sum(f for f, _ in flags)
    errors = sum(w for _, w in flags)
    both = sum(f and w for f, w in flags)
    return ReviewFlagMetrics(
        flagged=flagged,
        errors=errors,
        flagged_and_wrong=both,
        precision=_rate(both, flagged),
        recall=_rate(both, errors),
    )
