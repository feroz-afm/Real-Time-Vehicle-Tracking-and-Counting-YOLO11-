import numpy as np

from vehicle_counter.drawing import draw_counts, draw_line, draw_track


def test_draw_track_returns_centroid_and_draws():
    f = np.zeros((300, 400, 3), np.uint8)
    cx, cy = draw_track(f, (100, 100, 200, 160), 7, "car")
    assert (cx, cy) == (150, 130)
    assert tuple(f[130, 150]) == (0, 255, 255)   # yellow centroid


def test_draw_line_is_red():
    f = np.zeros((200, 200, 3), np.uint8)
    draw_line(f, 120)
    assert tuple(f[120, 100]) == (0, 0, 255)


def test_draw_counts_changes_frame():
    f = np.zeros((300, 400, 3), np.uint8)
    draw_counts(f, {"car": 3}, ("car", "bus"))
    assert f.any()
