# Configuration

| Setting | CLI flag | Default | Effect |
|---|---|---|---|
| Model | `--model` | `yolo11m.pt` | `n`/`s` are faster; `l`/`x` are more accurate |
| Confidence | `--conf` | `0.10` | Lower finds more small vehicles but adds false boxes |
| IoU | `--iou` | `0.50` | NMS overlap threshold |
| Image size | `--imgsz` | `1280` | Larger finds more small vehicles but is slower |
| Line position | `--line` | `0.62` | Fraction of frame height for the counting line |
| Tracker | `--tracker` | `configs/bytetrack_low.yaml` | The default `bytetrack.yaml` or `botsort.yaml` also work |
| Device | `--device` | auto | `0` for GPU, `cpu` for CPU |
| H.264 copy | `--h264` | off | Also write a browser-playable video |
| Summary | `--summary out.json` | off | Save counts per class and direction |

## Tips
- **Line in the wrong place?** Put it where vehicles cross clearly and are not hidden, often between 0.5 and 0.7.
- **Same vehicle counted twice?** That happens after an ID switch. Increase `track_buffer`, or raise `conf` slightly.
- **Missed small vehicles?** Keep `imgsz` at 1280 and use `yolo11m` or larger.
