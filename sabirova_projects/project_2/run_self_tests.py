from num_series import mean, median, simple_moving_average, simple_moving_average_deque

def run():
    print("Запуск самопроверок без pytest...")
    assert mean([1, 2, 3]) == 2.0
    assert median([1, 2, 3, 4]) == 2.5
    assert simple_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]
    assert simple_moving_average_deque([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]
    print("ВСЕ БАЗОВЫЕ ТЕСТЫ ПРОЙДЕНЫ УСПЕШНО!")

if __name__ == "__main__":
    run()