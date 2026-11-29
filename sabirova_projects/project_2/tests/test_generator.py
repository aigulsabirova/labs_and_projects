import pytest
from num_series.generator import (
    random_series, sine_series, trend_series, _validate_n, v3_series
)

class TestValidateN:
    @pytest.mark.parametrize("n", [1, 5, 100, 1000])
    def test_positive_int_passes(self, n):
        _validate_n(n)

    @pytest.mark.parametrize("n", [0, -1, -100, 3.5, -0.1, 1.0000001])
    def test_bad_numbers_rejected(self, n):
        with pytest.raises(ValueError, match="положительным целым"):
            _validate_n(n)

    @pytest.mark.parametrize("n", ["5", "abc", None, [5], {"n": 5}])
    def test_bad_types_rejected(self, n):
        with pytest.raises(ValueError):
            _validate_n(n)

    def test_float_integral_passes(self):
        _validate_n(3.0)

class TestSeries:
    def test_random_bounds_and_seed(self):
        data = random_series(100, low=-5, high=5, seed=0)
        assert all(-5 <= x <= 5 for x in data)
        assert random_series(10, seed=1) == random_series(10, seed=1)
        with pytest.raises(ValueError):
            random_series(5, low=10, high=5)

    def test_sine_no_noise(self):
        data = sine_series(100, amplitude=2.0, noise=0.0)
        assert all(-2.0 - 1e-9 <= x <= 2.0 + 1e-9 for x in data)

    def test_trend_linear(self):
        data = trend_series(5, start=0, step=2.0, noise=0.0)
        assert data == [0.0, 2.0, 4.0, 6.0, 8.0]

    def test_v3_series(self):
        data = v3_series(10, seed=42)
        assert len(data) == 10