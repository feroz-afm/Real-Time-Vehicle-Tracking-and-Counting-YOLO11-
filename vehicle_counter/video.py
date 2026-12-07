"""Video helpers: open input, create writer, convert to browser-friendly H.264."""
import shutil
import subprocess
from pathlib import Path

import cv2


def open_video(path):
    cap = cv2.VideoCapture(str(path))
    if not cap.isOpened():
        raise FileNotFoundError(f"Cannot open video: {path}")
    w = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    h = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
    fps = cap.get(cv2.CAP_PROP_FPS) or 25
    return cap, w, h, fps


def create_writer(path, fps, w, h):
    Path(path).parent.mkdir(parents=True, exist_ok=True)
    return cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))


def to_h264(src, dst=None):
    """Re-encode with libx264 / yuv420p / faststart so browsers and notebooks can play it."""
    if not shutil.which("ffmpeg"):
        raise RuntimeError("ffmpeg is not installed")
    dst = dst or str(Path(src).with_name(Path(src).stem + "_h264.mp4"))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-vcodec", "libx264", "-pix_fmt",
                    "yuv420p", "-movflags", "+faststart", "-an", dst], check=True)
    return dst
