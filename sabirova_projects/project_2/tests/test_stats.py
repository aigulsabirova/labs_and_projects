import pytest
from num_series.stats import mean, median, spread, summarize, max_min_info

class TestStats:
    @pytest.mark.parametrize("data,expected", [
        ([1], 1.0), ([1, 2, 3], 2.0), ([1, 2, 3, 4], 2.5),
        ([-5, 5], 0.0), ([0, 0, 0], 0.0)
    ])
    def test_mean(self, data, expected):
        assert mean(data) == pytest.approx(expected)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="пуст"):
            mean([])
            median([])
            spread([])
            summarize([])

    @pytest.mark.parametrize("data,expected", [
        ([1], 1), ([1, 2, 3], 2), ([3, 1, 2], 2), 
        ([1, 2, 3, 4], 2.5), ([-3, -1, -2], -2)
    ])
    def test_median(self, data, expected):
        assert median(data) == pytest.approx(expected)

    def test_median_outlier(self):
        assert median([1, 2, 3, 4, 1000]) == 3

    def test_summarize_and_max_min(self):
        s = summarize([1, 2, 3, 4, 5])
        assert s["mean"] == 3.0
        info = max_min_info([1, 5, 2, 8])
        assert info["diff_abs"] == 7
        assert info["max_index"] == 3
        assert info["min_index"] == 0