"""Sliding fixed-count window for finite numeric observations."""
from collections import deque
from math import isfinite


class RollingStats:
    def __init__(self, window):
        if not isinstance(window, int) or isinstance(window, bool) or window <= 0:
            raise ValueError("window must be a positive integer")
        self.window = window
        self._values = deque()
        self._mins = deque()
        self._maxs = deque()
        self._index = 0
        self._sum = 0.0

    def add(self, value):
        x = float(value)
        if not isfinite(x):
            raise ValueError("observation must be finite")
        index = self._index
        self._index += 1
        if len(self._values) == self.window:
            old_index, old_x = self._values.popleft()
            self._sum -= old_x
            if self._mins[0][0] == old_index:
                self._mins.popleft()
            if self._maxs[0][0] == old_index:
                self._maxs.popleft()
        self._values.append((index, x))
        self._sum += x
        while self._mins and self._mins[-1][1] > x:
            self._mins.pop()
        while self._maxs and self._maxs[-1][1] < x:
            self._maxs.pop()
        self._mins.append((index, x))
        self._maxs.append((index, x))
        return self

    @property
    def count(self):
        return len(self._values)

    @property
    def total(self):
        return self._sum

    @property
    def mean(self):
        return self._sum / self.count if self.count else None

    @property
    def minimum(self):
        return self._mins[0][1] if self.count else None

    @property
    def maximum(self):
        return self._maxs[0][1] if self.count else None
