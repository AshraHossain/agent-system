"""Synthetic labelled evaluation set with deliberate faults.

The point of every case: the metric code needs each kind of error to actually happen, or the
offline harness would score 1.0 everywhere and never touch most of its branches. A mock set that
scores perfectly measures the plumbing, not the pipeline.

Cases:
  perfect.png          one plate, read exactly, box matches  -> TP, exact, unflagged
  ocr-slip.png         one plate; reader returns 'I' for '1' -> TP, wrong text, flagged
  miss.png             one plate; detector misses it         -> FN
  false-alarm.png      no plate; detector invents one        -> FP
  bad-box.png          one plate; detector box barely overlaps -> FN at IoU=0.5
  empty.png            no labelled plate, no detection       -> no contribution
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw

from platewatch.contracts import BoundingBox
from platewatch.core.evaluation import EvalManifest, LabelledImage, LabelledPlate
from platewatch.vision.scripted import Plan, ScriptedVision, pixel_key

GOOD_BOX = BoundingBox(x_min=60, y_min=120, x_max=260, y_max=170)
# Barely overlaps GOOD_BOX: IoU well below 0.5.
BAD_BOX = BoundingBox(x_min=200, y_min=160, x_max=260, y_max=170)
PHANTOM_BOX = BoundingBox(x_min=10, y_min=10, x_max=80, y_max=40)


def _draw(path: Path, text: str, box: BoundingBox | None, seed: int) -> Image.Image:
    img = Image.new("RGB", (320, 200), (40 + seed * 10, 60, 90))
    if box is not None:
        d = ImageDraw.Draw(img)
        d.rectangle(box.as_tuple(), fill=(240, 240, 240), outline=(0, 0, 0))
        d.text((box.x_min + 10, box.y_min + 10), text, fill=(0, 0, 0))
    img.save(path)
    return Image.open(path).convert("RGB")


def build_eval_set(root: Path) -> tuple[EvalManifest, ScriptedVision]:
    """Write six images into ``root`` and return the manifest and a scripted backend.

    The backend's behaviour per image is set from inside this fixture: tests never reach into
    the pipeline to change outputs.
    """
    plans: dict[str, Plan] = {}

    # perfect: correct box, correct reading
    img = _draw(root / "perfect.png", "ABC 1234", GOOD_BOX, 0)
    plans[pixel_key(img)] = [(GOOD_BOX, 0.95, "ABC 1234", 0.98)]

    # ocr-slip: correct box, 1->I misread
    img = _draw(root / "ocr-slip.png", "XYZ 1234", GOOD_BOX, 1)
    plans[pixel_key(img)] = [(GOOD_BOX, 0.93, "XYZ I234", 0.45)]  # low ocr_conf -> needs-review

    # miss: plate drawn but detector produces nothing
    img = _draw(root / "miss.png", "LMN 5678", GOOD_BOX, 2)
    plans[pixel_key(img)] = []

    # false-alarm: nothing in the picture, detector hallucinates
    img = _draw(root / "false-alarm.png", "", None, 3)
    plans[pixel_key(img)] = [(PHANTOM_BOX, 0.4, "QQQ 0000", 0.9)]

    # bad-box: plate present, box localised poorly (below the IoU threshold)
    img = _draw(root / "bad-box.png", "PQR 4321", GOOD_BOX, 4)
    plans[pixel_key(img)] = [(BAD_BOX, 0.9, "PQR 4321", 0.9)]

    # empty: no plate labelled, nothing detected
    img = _draw(root / "empty.png", "", None, 5)
    plans[pixel_key(img)] = []

    manifest = EvalManifest(
        name="synthetic",
        notes="Deliberate faults so metrics exercise every branch.",
        images=(
            LabelledImage(
                file="perfect.png", plates=(LabelledPlate(text="ABC1234", box=GOOD_BOX),)
            ),
            LabelledImage(
                file="ocr-slip.png", plates=(LabelledPlate(text="XYZ1234", box=GOOD_BOX),)
            ),
            LabelledImage(file="miss.png", plates=(LabelledPlate(text="LMN5678", box=GOOD_BOX),)),
            LabelledImage(file="false-alarm.png", plates=()),
            LabelledImage(
                file="bad-box.png", plates=(LabelledPlate(text="PQR4321", box=GOOD_BOX),)
            ),
            LabelledImage(file="empty.png", plates=()),
        ),
    )
    return manifest, ScriptedVision(plans)
