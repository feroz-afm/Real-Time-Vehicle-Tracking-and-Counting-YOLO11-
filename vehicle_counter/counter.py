"""Count each tracked vehicle once when its centroid crosses a horizontal line."""
from collections import defaultdict


class LineCounter:
    """Counts a track the first time its centroid moves across ``line_y`` (in either direction)."""

    def __init__(self, line_y):
        self.line_y = line_y
        self.prev_y = {}
        self.counted_ids = set()
        self.counts = defaultdict(int)
        self.direction = defaultdict(int)   # "down" (top -> bottom) and "up" (bottom -> top)

    def update(self, track_id, class_name, cy):
        """Feed one tracked centroid. Returns True if this call counted the vehicle."""
        prev = self.prev_y.get(track_id)
        self.prev_y[track_id] = cy
        if prev is None or track_id in self.counted_ids:
            return False
        if prev < self.line_y <= cy:
            self.direction["down"] += 1
        elif prev > self.line_y >= cy:
            self.direction["up"] += 1
        else:
            return False
        self.counted_ids.add(track_id)
        self.counts[class_name] += 1
        return True

    @property
    def total(self):
        return sum(self.counts.values())
