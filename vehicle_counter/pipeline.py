"""Detect, track and count vehicles in a video and save the annotated result."""
from .config import Settings
from .counter import LineCounter
from .drawing import draw_counts, draw_line, draw_track
from .video import create_writer, open_video


def iter_tracks(result, names, allowed):
    """Yield ((x1, y1, x2, y2), track_id, class_name) for tracked boxes of allowed classes."""
    boxes = result.boxes
    if boxes is None or boxes.id is None:
        return
    xyxy = boxes.xyxy.cpu().numpy() if hasattr(boxes.xyxy, "cpu") else boxes.xyxy
    clss = boxes.cls.cpu().numpy() if hasattr(boxes.cls, "cpu") else boxes.cls
    ids = boxes.id.cpu().numpy() if hasattr(boxes.id, "cpu") else boxes.id
    for (x1, y1, x2, y2), c, tid in zip(xyxy, clss, ids, strict=True):
        name = names.get(int(c), str(int(c)))
        if name in allowed:
            yield (int(x1), int(y1), int(x2), int(y2)), int(tid), name


def process_frame(frame, result, names, counter, settings):
    draw_line(frame, counter.line_y)
    for box, tid, name in iter_tracks(result, names, settings.classes):
        _, cy = draw_track(frame, box, tid, name)
        counter.update(tid, name, cy)
    draw_counts(frame, counter.counts, settings.classes)
    return frame
