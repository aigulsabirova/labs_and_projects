import argparse
import csv
import sys
from typing import List, Optional
from num_series import (
    v3_series, summarize, max_min_info,
    simple_moving_average, simple_moving_average_naive, exponential_moving_average,
    benchmark_moving_average,
    save_series_json, load_series_auto
)

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Вариант 3 - Лаба 5.1")
    parser.add_argument("--n", type=int, default=1000, help="количество точек")
    parser.add_argument("--window", type=int, default=10, help="размер окна (k)")
    parser.add_argument("--alpha", type=float, default=0.3, help="коэффициент EMA")
    parser.add_argument("--seed", type=int, default=42, help="зерно ГПСЧ")
    parser.add_argument("--load", metavar="PATH", help="загрузить ряд из файла")
    parser.add_argument("--save", metavar="PATH", help="сохранить ряд в JSON")
    parser.add_argument("--export", metavar="FILE", help="экспорт в CSV")
    parser.add_argument("--benchmark", action="store_true", help="замерить время выполнения SMA (list vs deque)")
    return parser

def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        if args.load:
            data = load_series_auto(args.load)
            source = f"загружен из файла: {args.load}"
        else:
            data = v3_series(args.n, args.seed)
            source = f"сгенерирован (n={args.n}, seed={args.seed})"
    except ValueError as err:
        print(f"Ошибка получения ряда: {err}", file=sys.stderr)
        return 1

    if args.save:
        try:
            save_series_json(data, args.save)
            print(f"[сохранено] {args.save} ({len(data)} точек)")
        except ValueError as err:
            print(f"Ошибка сохранения: {err}", file=sys.stderr)
            return 1

    try:
        stats = summarize(data)
        extra = max_min_info(data)
        sma_run = simple_moving_average(data, args.window)
        sma_naive = simple_moving_average_naive(data, args.window)
        ema = exponential_moving_average(data, args.alpha)
    except ValueError as err:
        print(f"Ошибка анализа: {err}", file=sys.stderr)
        return 1

    print("=" * 60)
    print(f"Источник: {source}")
    print("-" * 60)
    print(f"Среднее: {stats['mean']:.4f} | Медиана: {stats['median']:.4f}")
    print(f"Разность max-min (по модулю): {extra['diff_abs']:.4f}")
    print(f"Индекс максимума: {extra['max_index']} | Индекс минимума: {extra['min_index']}")
    print("-" * 60)

    print(f"Первые 5 чисел исходного: {[round(x, 3) for x in data[:5]]}")
    print(f"Первые 5 чисел SMA:       {[round(x, 3) for x in sma_run[:5]]}")
    print(f"Первые 5 чисел EMA:       {[round(x, 3) for x in ema[:5]]}")
    print("-" * 60)

    sma_run_rounded = [round(x, 10) for x in sma_run]
    sma_naive_rounded = [round(x, 10) for x in sma_naive]
    if sma_run_rounded == sma_naive_rounded:
        print("ПРОВЕРКА: Обе реализации SMA работают корректно (совпадают).")
    else:
        print("ОШИБКА: Реализации SMA дают разные результаты!")
    print("=" * 60)

    if args.export:
        try:
            with open(args.export, "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(["i", "value"])
                for i, v in enumerate(data):
                    w.writerow([i, v])
            print(f"[экспортировано в CSV] {args.export}")
        except OSError as err:
            print(f"Ошибка экспорта CSV: {err}", file=sys.stderr)

    if args.benchmark:
        print("-" * 60)
        print("Замер времени выполнения SMA (среднее за 1000 повторов):")
        try:
            timings = benchmark_moving_average(data, args.window, repeats=1000)
            print(f"  list  : {timings['list']:.8f} c")
            print(f"  deque : {timings['deque']:.8f} c")
            if timings['deque'] > 0:
                print(f"  отношение (list/deque): {timings['list']/timings['deque']:.2f}")
        except ValueError as err:
            print(f"Ошибка бенчмарка: {err}", file=sys.stderr)
        print("=" * 60)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())