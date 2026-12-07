"""Draw boxes, centroids, ID labels, the counting line and the counters."""
import cv2

from .config import COUNT_COLOR, LINE_COLOR, TRACK_COLOR

FONT = cv2.FONT_HERSHEY_SIMPLEX
ID_SCALE, ID_THICK = 0.55, 2
COUNT_SCALE, COUNT_THICK = 0.90, 2


def draw_line(frame, line_y):
    cv2.line(frame, (0, line_y), (frame.shape[1], line_y), LINE_COLOR, 3)
