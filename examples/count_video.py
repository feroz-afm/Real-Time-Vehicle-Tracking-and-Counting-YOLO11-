"""Minimal Python API example.

Run from the repository root:
    python examples/count_video.py path/to/traffic.mp4
"""
import sys

from vehicle_counter.config import Settings
from vehicle_counter.pipeline import process_video

if __name__ == "__main__":
    src = sys.argv[1] if len(sys.argv) > 1 else "traffic.mp4"
    summary = process_video(src, "outputs/example.mp4", Settings(model="yolo11n.pt", imgsz=960))
    print("Total vehicles:", summary["total"])
    for name, n in sorted(summary["counts"].items()):
        print(f"  {name:<11} {n}")
    print("Direction:", summary["direction"])
