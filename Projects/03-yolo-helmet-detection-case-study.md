# Project 3: YOLO Helmet-Detection Case Study (Rwanda)

**Status: built on your own real project spec** — [`../YOLO/README.md`](../YOLO/README.md), a genuinely thorough applied project plan you already wrote (in Arabic). This document is an English-language case-study walkthrough of that plan, not a replacement for it — read the original.

## Problem Statement

Detect motorcycles and classify whether the driver and passenger are wearing helmets, from street camera footage, specifically calibrated to Kigali/Rwanda conditions rather than relying solely on existing public datasets collected elsewhere (mostly India/Southeast Asia).

## Architecture

Exactly the phased plan from `../YOLO/README.md`, section 5:

```text
Phase 1: Train a baseline YOLO model on a public dataset (e.g. Roboflow's Mapua University
         Motorcycle Helmet Detection Dataset), test it on local Kigali footage to find weaknesses
Phase 2: Fine-tune (transfer learning, ../Computer-Vision/03-architectures-resnet18.md's
         concept applied to YOLO) on a combined public + locally-collected dataset
Phase 3: Add tracking (ByteTrack) so each motorcycle is counted once, not once per frame
Phase 4: Build a Streamlit/Gradio interface for uploading a video and viewing results
Phase 5: Evaluate with mAP50/precision/recall, with special attention to the no_helmet
         classes specifically (../Computer-Vision/02-object-detection-fundamentals.md)
```

## Tools

Ultralytics YOLO, Roboflow/CVAT/Label Studio (annotation), ByteTrack, Streamlit or Gradio.

## Implementation Steps

1. Read `../YOLO/README.md` in full — it already specifies the classes (5, including `rider_no_helmet`/`passenger_no_helmet`), candidate dataset sources with real links, and the ethics section.
2. Read [`../Computer-Vision/04-yolo-and-realtime-detection.md`](../Computer-Vision/04-yolo-and-realtime-detection.md)'s training section and `../YOLO/treain_YOLO.ipynb` for the practical training mechanics.
3. Download one candidate public dataset named in `../YOLO/README.md` and train Phase 1's baseline, following the `model.train(data="data.yaml", epochs=50, imgsz=960, batch=16)` pattern from that README.
4. Evaluate the Phase 1 model's actual failure modes on any locally-representative footage you can ethically and safely obtain — this is the step `../YOLO/README.md` explicitly calls out as the reason for Phase 1 existing at all (to find where a dataset trained elsewhere breaks down locally).
5. Document the gap you find — class imbalance, lighting conditions, helmet styles — in a short report, directly extending `../YOLO/README.md`'s section 7 ("challenges and how to address them") with your own concrete findings.

## Code

```python
# The tracking + counting logic from ../YOLO/README.md, section 5, phase 3 — your own project's
# real, working example of exactly this pattern:
from ultralytics import YOLO

model = YOLO("runs/detect/train2/weights/best.pt")
no_helmet_ids = set()
names = model.names

for r in model.track(source="kigali.mp4", persist=True, tracker="bytetrack.yaml", stream=True):
    if r.boxes.id is None:
        continue
    for cls, tid in zip(r.boxes.cls.int().tolist(), r.boxes.id.int().tolist()):
        if "no_helmet" in names[cls]:
            no_helmet_ids.add(tid)

print("Count of people without helmets:", len(no_helmet_ids))
```

## Testing

```text
- Verify a single motorcycle passing through the frame is counted ONCE, not once per frame
  it appears in (the entire point of adding tracker="bytetrack.yaml" over plain predict())
- Spot-check a sample of "no_helmet" classifications against the actual video manually —
  these are the rarest, most important class and the one most worth manually verifying
```

## Common Errors

- Training only on public data and never checking against local footage at all — this skips the entire point of Phase 1 as `../YOLO/README.md` defines it.
- Forgetting `persist=True` in `model.track(...)` — without it, object IDs aren't maintained across frames, breaking the entire "count once" logic above.

## Improvements to Try

- The "ideas for later" section of your own `../YOLO/README.md` (ANPR license plate reading, edge deployment via ONNX/TFLite export) are genuine next steps once the core detection pipeline works.

## Ethics — carried forward directly from your own README

Blur faces and license plates in anything shared publicly; this is for awareness/statistics, not identifying individuals; always film from a safe location; respect dataset licenses (CC BY requires attribution). These are your own stated constraints — keep them non-negotiable regardless of how the technical implementation evolves.

## What I Learned / What I'd Improve

> Fill this in after completing the project — specifically: what was the single biggest gap between the public dataset's performance and locally-representative footage, and does it match what `../YOLO/README.md`'s section 7 anticipated?
