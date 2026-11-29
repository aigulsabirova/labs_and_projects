import random
import pytest
from num_series.moving_average import (
    simple_moving_average, centered_moving_average,
    exponential_moving_average, benchmark_moving_average
)

class TestMovingAverage:
    def test_sma(self):
        assert simple_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]
        assert simple_moving_average([1, 2], 2) == [1.5]

    def test_sma_errors(self):
        with pytest.raises(ValueError):
            simple_moving_average([], 1)
        with pytest.raises(ValueError):
            simple_moving_average([1, 2, 3], 5)

    def test_cma(self):
        assert centered_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]
        with pytest.raises(ValueError):
            centered_moving_average([1, 2, 3, 4], 2)

    def test_ema(self):
        assert exponential_moving_average([1.0, 2.0, 3.0], alpha=0.5) == [1.0, 1.5, 2.25]

    def test_benchmark(self):
        data = list(range(100))
        res = benchmark_moving_average(data, window=5, repeats=10)
        assert "list" in res and "deque" in res