# Rolling Window Stats

Fixed-width sliding window sum, mean, minimum and maximum with amortized constant-time monotonic queues.

## Use

Python 3.10+; no external dependencies. From this directory:

```python
from rolling_stats import RollingStats

window = RollingStats(3)
for x in [9, 3, 6, 12]:
    window.add(x)
assert (window.mean, window.minimum, window.maximum) == (7, 3, 12)
```

## Tests

```sh
python -m unittest -v
```

## Design and limitations

Storage is O(window); each observation enters and leaves each deque at most once, yielding amortized O(1) updates and constant-time queries. Outputs use available observations during warmup, not None until the full window fills. Empty extrema and mean are None. The running floating-point sum may accumulate rounding error and extreme inputs can overflow. Window size is a fixed count rather than elapsed time.

## License

MIT.
