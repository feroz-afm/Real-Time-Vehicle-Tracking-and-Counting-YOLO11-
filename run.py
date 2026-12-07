"""Command-line entry point.

Examples:
    python run.py --source "Vehicle Dataset Sample (Feroz).mp4"
    python run.py --source traffic.mp4 --output outputs/result.mp4 --line 0.55 --h264
    python run.py --source traffic.mp4 --model yolo11n.pt --imgsz 960 --conf 0.25
"""
import argparse
import json

from vehicle_counter.config import Settings
from vehicle_counter.pipeline import process_video
from vehicle_counter.video import to_h264


def main():
    d = Settings()
    ap = argparse.ArgumentParser(description="YOLO11 vehicle tracking and line counting")
    ap.add_argument("--source", required=True, help="input video")
    ap.add_argument("--output", default="outputs/vehicle_tracking_counting.mp4")
    ap.add_argument("--model", default=d.model, help="yolo11n/s/m/l/x.pt")
    ap.add_argument("--conf", type=float, default=d.conf)
    ap.add_argument("--iou", type=float, default=d.iou)
    ap.add_argument("--imgsz", type=int, default=d.imgsz)
    ap.add_argument("--line", type=float, default=d.line_ratio, help="line position as a fraction of height")
    ap.add_argument("--tracker", default=d.tracker)
    ap.add_argument("--device", default=None)
    ap.add_argument("--h264", action="store_true", help="also write a browser-playable H.264 copy")
    ap.add_argument("--summary", help="save the counts as JSON")
    a = ap.parse_args()

    s = Settings(model=a.model, conf=a.conf, iou=a.iou, imgsz=a.imgsz, line_ratio=a.line, tracker=a.tracker,
                 device=a.device)
    summary = process_video(a.source, a.output, s)
    if a.h264:
        summary["h264"] = to_h264(a.output)
        print("H.264 copy:", summary["h264"])
    if a.summary:
        with open(a.summary, "w") as f:
            json.dump(summary, f, indent=2)


if __name__ == "__main__":
    main()
