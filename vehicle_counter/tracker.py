"""ByteTrack settings tuned for low-confidence, long-lived tracks."""
from pathlib import Path

import yaml

LOW_THRESHOLD_BYTETRACK = {
    "tracker_type": "bytetrack",
    "track_high_thresh": 0.15,   # first association threshold (lower than default 0.25)
    "track_low_thresh": 0.05,    # second association for weak boxes
    "new_track_thresh": 0.12,    # start tracks even for weaker detections
    "track_buffer": 90,          # keep lost tracks for 90 frames (~3 s) to survive occlusions
    "match_thresh": 0.8,
    "fuse_score": True,
}


def write_tracker_yaml(path, cfg=None):
    """Write a tracker YAML file and return its path."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w") as f:
        yaml.safe_dump(cfg or LOW_THRESHOLD_BYTETRACK, f)
    return str(path)
