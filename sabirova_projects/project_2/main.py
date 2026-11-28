import argparse
import csv
import json
import sys
from typing import List, Optional
from num_series import (
    v3_series, summarize, max_min_info,
    simple_moving_average, simple_moving_average_naive, exponential_moving_average
)

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Вариант 3")
    parser.add_argument("--n", type=int, default=1000, help="количество точек")
    parser.add_argument("--window", type=int, default=5, help="размер окна (k)")
    parser.add_argument("--alpha", type=float, default=0.3, help="коэффициент EMA")
    parser.add_argument("--seed", type=int, default=42, help="зерно ГПСЧ")
    parser.add_argument("--export", metavar="FILE", help="экспорт в CSV")
    parser.add_argument("--json", metavar="FILE", help="экспорт в JSON")
    return parser

def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)

    try:
        data = v3_series(args.n, args.seed)
        stats = summarize(data)
        extra = max_min_info(data)
        sma_run = simple_moving_average(data, args.window)
        sma_naive = simple_moving_average_naive(data, args.window)
        ema = exponential_moving_average(data, args.alpha)
    except ValueError as err:
        print(f"Ошибка: {err}", file=sys.stderr)
        return 1

    print("=" * 60)
    print(f"Ряд: x[i] = sin(0.1*i) + шум | n={args.n}, k={args.window}")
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

    if args.json:
        try:
            payload = {"data": data, "stats": stats, "extra": extra, "sma": sma_run}
            with open(args.json, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2, ensure_ascii=False)
            print(f"[экспортировано в JSON] {args.json}")
        except OSError as err:
            print(f"Ошибка экспорта JSON: {err}", file=sys.stderr)

    return 0
if __name__ == "__main__":
    raise SystemExit(main())