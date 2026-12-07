from vehicle_counter.counter import LineCounter


def test_counts_downward_crossing_once():
    c = LineCounter(100)
    assert not c.update(1, "car", 80)      # first sighting: no previous position
    assert c.update(1, "car", 105)         # crossed downwards
    assert not c.update(1, "car", 90)      # crossing back is not counted again
    assert c.counts["car"] == 1 and c.direction["down"] == 1


def test_counts_upward_crossing():
    c = LineCounter(100)
    c.update(2, "bus", 130)
    assert c.update(2, "bus", 100)         # landing exactly on the line counts
    assert c.direction["up"] == 1 and c.counts["bus"] == 1


def test_no_count_without_crossing():
    c = LineCounter(100)
    for y in (10, 40, 70, 99):
        c.update(3, "truck", y)
    assert c.total == 0


def test_separate_ids_counted_separately():
    c = LineCounter(50)
    for tid in (1, 2, 3):
        c.update(tid, "motorcycle", 40)
        c.update(tid, "motorcycle", 60)
    assert c.counts["motorcycle"] == 3 and c.total == 3
