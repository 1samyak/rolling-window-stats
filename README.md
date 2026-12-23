# Rolling window statistics

Tracking the minimum, maximum and average of the most recent samples does not require scanning the entire window each time. `RollingStats` keeps the running sum and monotonic queues for extrema.

## Example

Python 3.10+, standard library:

```python
from rolling_stats import RollingStats
latency = RollingStats(3)
for value in [9, 3, 6, 12]:
    latency.add(value)
print(latency.count, latency.total, latency.mean, latency.minimum, latency.maximum)
```

```text
3 21.0 7.0 3.0 12.0
```

Once the fourth sample arrives, 9 drops out: the active window is `[3, 6, 12]`. Query cost is constant, update cost amortized constant, and memory scales with the count window. During warmup it reports available observations; empty mean and extrema are `None`. This is not a time-based window and floating-point running sums can drift.

```sh
python -m unittest -v
```

MIT.
