import time

_offset = 0


def now():
    return time.time() + _offset


def move(seconds):
    """For tests only."""
    global _offset
    _offset += seconds
