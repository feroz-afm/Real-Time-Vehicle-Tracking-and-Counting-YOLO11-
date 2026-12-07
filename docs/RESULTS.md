# Results

The uploaded notebook does not keep its outputs (the annotated video and the final counts), so no numbers are
reported here yet.

## How to reproduce
```bash
python run.py --source "Vehicle Dataset Sample (Feroz).mp4" --h264 --summary outputs/summary.json
```
`outputs/summary.json` then contains:
- per-class counts,
- the total,
- the up and down counts,
- the number of frames processed.

## What to expect
- Every vehicle gets a stable ID, and is counted once when its centroid crosses the red line.
- The low confidence threshold and the large input size help with small, far-away vehicles.
