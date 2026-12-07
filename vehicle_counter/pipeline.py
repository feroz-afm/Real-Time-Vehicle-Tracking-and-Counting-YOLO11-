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


def process_video(video_in, video_out, settings=None, model=None, log_every=100):
    """Run the full pipeline and return {'counts', 'total', 'direction', 'frames'}."""
    settings = settings or Settings()
    if model is None:
        from ultralytics import YOLO
        model = YOLO(settings.model)

    cap, w, h, fps = open_video(video_in)
    writer = create_writer(video_out, fps, w, h)
    counter = LineCounter(int(h * settings.line_ratio))
    frames = 0
    try:
        while True:
            ok, frame = cap.read()
            if not ok:
                break
            frames += 1
            result = model.track(frame, persist=True, tracker=settings.tracker, conf=settings.conf,
                                 iou=settings.iou, imgsz=settings.imgsz, device=settings.device, verbose=False)[0]
            writer.write(process_frame(frame, result, model.names, counter, settings))
            if log_every and frames % log_every == 0:
                print(f"{frames} frames, total counted: {counter.total}")
    finally:
        cap.release()
        writer.release()
    summary = {"counts": dict(counter.counts), "total": counter.total, "direction": dict(counter.direction),
               "frames": frames, "output": str(video_out)}
    print("Done:", summary)
    return summary
