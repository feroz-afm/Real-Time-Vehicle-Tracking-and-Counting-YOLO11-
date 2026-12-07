<div align="center">

# 🚗 Real-Time Vehicle Tracking & Counting with YOLO11

**Detect, track and count vehicles in traffic video: YOLO11 detection, ByteTrack IDs and a virtual counting line, built with Python and OpenCV.**

</div>

<div align="center">

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![YOLO11](https://img.shields.io/badge/YOLO11-Ultralytics-111F68)
![ByteTrack](https://img.shields.io/badge/Tracker-ByteTrack-orange)
![OpenCV](https://img.shields.io/badge/OpenCV-5C3EE8?logo=opencv&logoColor=white)
![Kaggle](https://img.shields.io/badge/Kaggle-GPU-20BEFF?logo=kaggle&logoColor=white)
![CI](https://github.com/feroz-afm/Real-Time-Vehicle-Tracking-and-Counting-YOLO11-/actions/workflows/ci.yml/badge.svg)
![License](https://img.shields.io/badge/License-Apache%202.0-blue)

</div>

## 📌 Overview
The pipeline reads a traffic video frame by frame:
1. **YOLO11** finds bicycles, cars, motorcycles, buses and trucks.
2. **ByteTrack** gives each vehicle a unique ID.
3. A vehicle is **counted once** when its centroid crosses a red virtual line.

The result is an annotated video with boxes, IDs, centroids and live per-class counters, useful for traffic monitoring and analytics.

## ✨ Features
- 🎯 Multi-class vehicle detection (bicycle, car, motorcycle, bus, truck)
- 🔁 Persistent IDs with a tuned, low-threshold ByteTrack
- 📏 Line-crossing counter: once per ID, per class, with **up and down direction**
- 🖍️ Clear overlay: yellow boxes, centroid dots, `ID:12 car` labels, green counters
- 🎬 Annotated MP4, plus a browser-playable H.264 copy
- ⚙️ CLI and Python API; JSON summary of counts
- ✅ Unit tests and GitHub Actions CI

## 🧠 How it works
```mermaid
flowchart LR
    A[Video frame] --> B[YOLO11m<br/>detect]
    B --> C[ByteTrack<br/>IDs]
    C --> D[Vehicle classes only]
    D --> E[Centroid y]
    E --> F{Crossed line?}
    F -- first time --> G[Count +1]
    F -- no --> H[Store y]
    G --> I[Draw + write frame]
    H --> I
```

### 1. Detection
- **YOLO11m**, COCO-pretrained, with `imgsz=1280` and `conf=0.10`.
- The large input size and low threshold keep **small and distant vehicles**, which a default setup would drop.

### 2. Tracking
- **ByteTrack** links boxes between frames.
- The custom [config](configs/bytetrack_low.yaml) uses lower thresholds, so weak boxes still join tracks.
- `track_buffer=90` keeps a lost vehicle's ID for about 3 s, through short occlusions.

### 3. Counting
- For every ID, the code remembers the centroid's previous `y`.
- If it moves from one side of the line to the other, the vehicle is counted **once**.
- Code: [`vehicle_counter/counter.py`](vehicle_counter/counter.py).
```python
crossed = (prev_y < LINE_Y <= cy) or (prev_y > LINE_Y >= cy)
if crossed and tid not in counted_ids:
    counted_ids.add(tid); counts[name] += 1
```

### 4. Direction
Every count is also recorded as **down** (top → bottom) or **up** (bottom → top), so two-way roads can be analysed.

### 5. Output
- Each frame shows yellow boxes, centroids, ID labels, the red counting line and the green counters.
- OpenCV saves `mp4v`. ffmpeg converts it to **H.264** so it plays inline in Kaggle, browsers and LinkedIn.

## 💡 Why these settings?
| Choice | Reason |
|---|---|
| `imgsz=1280` | Small vehicles keep enough pixels to be detected |
| `conf=0.10` | Weak detections are passed on to the tracker instead of being dropped |
| Low ByteTrack thresholds | IDs keep going even when confidence dips |
| `track_buffer=90` | IDs survive short occlusions, so fewer double counts |
| Line at 62 % of the height | Vehicles are large and clearly separated there |

## ⚙️ Installation
```bash
git clone https://github.com/feroz-afm/Real-Time-Vehicle-Tracking-and-Counting-YOLO11-.git
cd Real-Time-Vehicle-Tracking-and-Counting-YOLO11-
pip install -r requirements.txt
```
- The YOLO11 weights download automatically on the first run.
- A GPU is recommended.
- `ffmpeg` is needed for `--h264`.

## 🚀 Quick start
```bash
python run.py --source "Vehicle Dataset Sample (Feroz).mp4" --h264 --summary outputs/summary.json
```
Outputs:
- `outputs/vehicle_tracking_counting.mp4`, the annotated video
- `…_h264.mp4`, the browser-playable copy
- `summary.json`, the counts

## 🧰 CLI options
| Flag | Default | Meaning |
|---|---|---|
| `--model` | `yolo11m.pt` | YOLO11 size (n/s/m/l/x) |
| `--conf` | `0.10` | Detection confidence |
| `--imgsz` | `1280` | Inference size |
| `--line` | `0.62` | Line position (fraction of the height) |
| `--tracker` | `configs/bytetrack_low.yaml` | Tracker config |
| `--h264` | off | Also write an H.264 copy |
| `--summary` | off | Save counts as JSON |

## 🐍 Python API
```python
from vehicle_counter.config import Settings
from vehicle_counter.pipeline import process_video

summary = process_video("traffic.mp4", "outputs/result.mp4", Settings(model="yolo11n.pt", line_ratio=0.55))
print(summary["counts"], summary["direction"])
```
See [examples/count_video.py](examples/count_video.py).

## 📓 Kaggle notebook
The original notebook is in [`notebooks/`](notebooks).
- Open it on Kaggle.
- Attach the dataset [vehicle-dataset-sample-feroz](https://www.kaggle.com/datasets/mdferozahmedafm/vehicle-dataset-sample-feroz).
- Turn on a GPU and run all cells.

## 🛠️ Configuration
- All settings: [docs/CONFIGURATION.md](docs/CONFIGURATION.md).
- Tracker thresholds: [configs/bytetrack_low.yaml](configs/bytetrack_low.yaml).
- Default run settings: [configs/default.yaml](configs/default.yaml).

## 🗂️ Project structure
```
vehicle_counter/
├── config.py      # classes, colours, Settings
├── tracker.py     # ByteTrack config writer
├── counter.py     # LineCounter (once per ID, per class, per direction)
├── drawing.py     # boxes, centroids, labels, line, counters
├── video.py       # video I/O + H.264 conversion
└── pipeline.py    # process_frame / process_video
run.py             # CLI
configs/           # bytetrack_low.yaml, default.yaml
notebooks/         # original Kaggle notebook
examples/          # Python API example
scripts/           # to_h264.sh
tests/             # pytest
docs/              # methodology, configuration, dataset, results, limitations
```

## 🗃️ Dataset
- Sample traffic video: [Kaggle dataset](https://www.kaggle.com/datasets/mdferozahmedafm/vehicle-dataset-sample-feroz).
- The model is COCO-pretrained YOLO11, used for inference only.
- Details: [docs/DATASET.md](docs/DATASET.md).

## 📊 Results
- The uploaded notebook does not include its saved outputs.
- Run the quick-start command to get the annotated video and `summary.json`, which has per-class counts, the total and the up/down split.
- See [docs/RESULTS.md](docs/RESULTS.md).

## ⚠️ Limitations
- No ground-truth comparison yet.
- ID switches can cause double counts.
- Class flicker (car ↔ truck).
- COCO classes only.
- Horizontal line only.

See [docs/LIMITATIONS.md](docs/LIMITATIONS.md).

## 🗺️ Roadmap
- [ ] Polygon or slanted counting zones
- [ ] Speed estimation from calibrated distance
- [ ] Fine-tuned model for Bangladeshi vehicles (CNG, rickshaw, easy-bike)
- [ ] Per-minute counts exported to CSV, with charts
- [ ] Webcam / RTSP live stream

## ❓ FAQ
**Why is a vehicle not counted?**
- Its centroid may not have crossed the line, or it was not tracked on both sides.
- Move the line with `--line`.

**Why is a vehicle counted twice?**
- Its ID changed after an occlusion.
- Increase `track_buffer`.

## 🧪 Tech stack
Python · Ultralytics YOLO11 · ByteTrack · OpenCV · NumPy · PyYAML · ffmpeg · Kaggle GPU

## 🤝 Contributing
Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).

## 📝 Changelog
See [CHANGELOG.md](CHANGELOG.md).

## 📖 Citation
If you use this project, please cite it with [CITATION.cff](CITATION.cff).

## 🙏 Acknowledgements
- [Ultralytics YOLO11](https://docs.ultralytics.com/models/yolo11/)
- [ByteTrack](https://github.com/FoundationVision/ByteTrack)
- [OpenCV](https://opencv.org/)

## 📜 License
[Apache License 2.0](LICENSE)

## 👤 Author
**Md Feroz Ahmed**, CSE, Pundra University of Science & Technology
[GitHub](https://github.com/feroz-afm) · [Kaggle](https://www.kaggle.com/mdferozahmedafm)

<div align="center">

⭐ If this project helped you, please give it a star!

</div>
