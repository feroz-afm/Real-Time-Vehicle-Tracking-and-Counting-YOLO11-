"""Default settings, the same values as the original Kaggle notebook."""
from dataclasses import dataclass, field

# Vehicle classes from the COCO-pretrained YOLO11 model
ALLOWED_CLASSES = ("bicycle", "car", "motorcycle", "bus", "truck")

# BGR colours
TRACK_COLOR = (0, 255, 255)   # yellow boxes, centroids and ID labels
COUNT_COLOR = (0, 255, 0)     # green counter text
LINE_COLOR = (0, 0, 255)      # red counting line


@dataclass
class Settings:
    model: str = "yolo11m.pt"
    conf: float = 0.10          # low threshold so small or distant vehicles are kept
    iou: float = 0.50
    imgsz: int = 1280           # large input size helps with small vehicles
    line_ratio: float = 0.62    # counting line at 62 % of the frame height
    tracker: str = "configs/bytetrack_low.yaml"
    device: str | None = None
    classes: tuple = field(default=ALLOWED_CLASSES)
