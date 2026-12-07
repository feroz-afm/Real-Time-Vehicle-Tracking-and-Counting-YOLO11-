import numpy as np

from vehicle_counter.config import Settings
from vehicle_counter.counter import LineCounter
from vehicle_counter.pipeline import iter_tracks, process_frame

NAMES = {0: "person", 2: "car", 7: "truck"}


class Boxes:
    def __init__(self, xyxy, cls, ids):
        self.xyxy = np.array(xyxy, float)
        self.cls = np.array(cls, float)
        self.id = None if ids is None else np.array(ids, float)


class Result:
    def __init__(self, boxes):
        self.boxes = boxes


def test_iter_tracks_filters_classes():
    r = Result(Boxes([[0, 0, 10, 10], [5, 5, 20, 20]], [0, 2], [1, 2]))
    out = list(iter_tracks(r, NAMES, Settings().classes))
    assert out == [((5, 5, 20, 20), 2, "car")]


def test_untracked_boxes_are_skipped():
    r = Result(Boxes([[0, 0, 10, 10]], [2], None))
    assert list(iter_tracks(r, NAMES, Settings().classes)) == []


def test_process_frame_counts_crossing():
    s, counter = Settings(), LineCounter(100)
    frame = np.zeros((200, 300, 3), np.uint8)
    process_frame(frame, Result(Boxes([[10, 60, 50, 90]], [7], [5])), NAMES, counter, s)    # cy = 75
    process_frame(frame, Result(Boxes([[10, 100, 50, 130]], [7], [5])), NAMES, counter, s)  # cy = 115
    assert counter.counts["truck"] == 1
