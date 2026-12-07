#!/usr/bin/env bash
# Convert an OpenCV mp4v video to browser-playable H.264.
# Usage: bash scripts/to_h264.sh outputs/vehicle_tracking_counting.mp4
set -e
in="$1"; out="${2:-${in%.mp4}_h264.mp4}"
ffmpeg -y -i "$in" -vcodec libx264 -pix_fmt yuv420p -movflags +faststart -an "$out"
echo "Saved $out"
