import random
import pytest
from num_series.moving_average import (
    simple_moving_average, centered_moving_average, exponential_moving_average
)
from num_series.deque_average import (
    simple_moving_average_deque, centered_moving_average_deque, exponential_moving_average_deque
)

class TestDequeAverage:
    def test_sma_matches(self):
        data = [random.uniform(-100, 100) for i in range(50)]
        for w in (1, 3, 5, 10):
            assert simple_moving_average_deque(data, w) == pytest.approx(simple_moving_average(data, w))

    def test_cma_matches(self):
        data = [random.uniform(-50, 50) for i in range(20)]
        for w in (1, 3, 5):
            assert centered_moving_average_deque(data, w) == pytest.approx(centered_moving_average(data, w))

    def test_ema_matches(self):
        data = [random.uniform(-10, 10) for i in range(30)]
        for alpha in (0.1, 0.5, 1.0):
            assert exponential_moving_average_deque(data, alpha) == pytest.approx(exponential_moving_average(data, alpha))

    def test_errors(self):
        with pytest.raises(ValueError):
            simple_moving_average_deque([], 3)
        with pytest.raises(ValueError):
            simple_moving_average_deque([1, 2], 5)