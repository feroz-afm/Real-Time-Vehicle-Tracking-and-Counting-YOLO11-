# Methodology

```mermaid
flowchart LR
    A[Traffic video] --> B[YOLO11m detection<br/>imgsz 1280 · conf 0.10]
    B --> C[ByteTrack<br/>low-threshold config]
    C --> D[Keep vehicle classes]
    D --> E[Centroid of each box]
    E --> F{Crossed the<br/>red line?}
    F -- yes, first time --> G[Count +1 for its class]
    F -- no --> H[Remember last y]
    G --> I[Draw boxes · IDs · counters]
    H --> I
    I --> J[Annotated MP4 → H.264]
```

## 1. Detection: YOLO11
- **YOLO11m** (COCO-pretrained, Ultralytics) detects bicycles, cars, motorcycles, buses and trucks.
- **`imgsz=1280`**, instead of 640, keeps small and distant vehicles visible.
- **`conf=0.10`**, a low threshold, keeps weak detections, so the tracker can link them instead of losing them.

## 2. Tracking: ByteTrack
- ByteTrack matches detections across frames and gives each vehicle a stable **ID**.
- The tuned config (`configs/bytetrack_low.yaml`) lowers the thresholds: high 0.15, low 0.05, new 0.12.
- `track_buffer=90` keeps lost tracks for about 3 s, so IDs survive short occlusions.

## 3. Counting: virtual line
- A horizontal line is drawn at **62 % of the frame height**.
- For every track ID, the code remembers the centroid's previous `y`.
- When `prev_y < line ≤ y` (moving down) or `prev_y > line ≥ y` (moving up), the vehicle is counted **once per ID**.
- Counts are kept per class, and also per direction (up and down).

## 4. Output
- Each frame shows:
  - yellow boxes,
  - centroid dots,
  - black ID labels such as `ID:12 car`,
  - the red counting line,
  - green counters.
- OpenCV writes `mp4v`. ffmpeg re-encodes it to **H.264 / yuv420p / faststart**, so it plays in browsers, notebooks and LinkedIn.
