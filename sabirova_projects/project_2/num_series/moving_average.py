from typing import List, Sequence

def _check_window(window: int, n: int) -> None:
    if not isinstance(window, int) or window < 1:
        raise ValueError("window должно быть целым числом >= 1")
    if window > n:
        raise ValueError(f"window ({window}) не может быть больше длины ряда ({n})")

def simple_moving_average(data: Sequence[float], window: int) -> List[float]:
    """SMA через бегущую сумму."""
    if not data:
        raise ValueError("Ряд пуст")
    _check_window(window, len(data))
    running = sum(data[:window])
    result = [running / window]
    for i in range(window, len(data)):
        running += data[i] - data[i - window]
        result.append(running / window)
    return result

def simple_moving_average_naive(data: Sequence[float], window: int) -> List[float]:
    """Наивная реализация SMA (через sum)."""
    if not data:
        raise ValueError("Ряд пуст")
    _check_window(window, len(data))
    return [sum(data[i:i+window]) / window for i in range(len(data) - window + 1)]

def exponential_moving_average(data: Sequence[float], alpha: float) -> List[float]:
    if not data:
        raise ValueError("Ряд пуст")
    if not (0 < alpha <= 1):
        raise ValueError("alpha должно удовлетворять 0 < alpha <= 1")
    result = [float(data[0])]
    for i in range(1, len(data)):
        result.append(alpha * data[i] + (1 - alpha) * result[-1])
    return result