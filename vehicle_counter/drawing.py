"""Draw boxes, centroids, ID labels, the counting line and the counters."""
import cv2

from .config import COUNT_COLOR, LINE_COLOR, TRACK_COLOR

FONT = cv2.FONT_HERSHEY_SIMPLEX
ID_SCALE, ID_THICK = 0.55, 2
COUNT_SCALE, COUNT_THICK = 0.90, 2


def draw_line(frame, line_y):
    cv2.line(frame, (0, line_y), (frame.shape[1], line_y), LINE_COLOR, 3)


def draw_track(frame, box, track_id, class_name):
    """Yellow box, centroid dot and a black label 'ID:7 car'."""
    x1, y1, x2, y2 = box
    cx, cy = (x1 + x2) // 2, (y1 + y2) // 2
    cv2.rectangle(frame, (x1, y1), (x2, y2), TRACK_COLOR, 2)
    cv2.circle(frame, (cx, cy), 4, TRACK_COLOR, -1)
    label = f"ID:{track_id} {class_name}"
    (tw, th), _ = cv2.getTextSize(label, FONT, ID_SCALE, ID_THICK)
    y_text = max(20, y1 - 8)
    cv2.rectangle(frame, (x1, y_text - th - 6), (x1 + tw + 6, y_text + 4), (0, 0, 0), -1)
    cv2.putText(frame, label, (x1 + 3, y_text), FONT, ID_SCALE, TRACK_COLOR, ID_THICK, cv2.LINE_AA)
    return cx, cy


def draw_counts(frame, counts, classes):
    """Green per-class counters in the top-left corner (alphabetical, as in the notebook)."""
    y = 40
    for name in sorted(classes):
        cv2.putText(frame, f"{name}: {counts.get(name, 0)}", (20, y), FONT, COUNT_SCALE, COUNT_COLOR,
                    COUNT_THICK, cv2.LINE_AA)
        y += 35
