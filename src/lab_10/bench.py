import csv
import timeit
from collections import deque
from pathlib import Path

from .linked_list import ll_prepend


def bench_queue(n: int) -> tuple[float, float]:
    """n раз list.pop(0) vs n раз deque.popleft()."""
    lst = list(range(n))
    dq = deque(range(n))

    t_list = timeit.timeit(lambda: lst.pop(0), number=n)
    t_deque = timeit.timeit(lambda: dq.popleft(), number=n)
    return t_list, t_deque


def bench_prepend(n: int) -> tuple[float, float]:
    """n раз list.insert(0, x) vs n раз ll_prepend."""
    lst: list = []
    head = None

    t_list = timeit.timeit(lambda: lst.insert(0, 0), number=n)

    def do_prepend():
        nonlocal head
        head = ll_prepend(head, 0)

    t_ll = timeit.timeit(do_prepend, number=n)
    return t_list, t_ll


def run_benchmarks(sizes=(10_000, 100_000)) -> list[dict]:
    results = []

    print(f"{'операция':<25} {'n':>8} {'list':>12} {'deque/ll':>12} {'во сколько раз':>14}")
    print("-" * 75)

    for n in sizes:
        # Очередь
        t_list, t_deque = bench_queue(n)
        ratio = t_list / t_deque if t_deque > 0 else float("inf")
        row = {
            "операция": "очередь (pop left)",
            "n": n,
            "list": round(t_list, 6),
            "deque/ll": round(t_deque, 6),
            "во сколько раз": round(ratio, 1),
        }
        results.append(row)
        print(f"{row['операция']:<25} {n:>8} {t_list:>12.6f} {t_deque:>12.6f} {ratio:>14.1f}")

        # Вставка в начало
        t_list, t_ll = bench_prepend(n)
        ratio = t_list / t_ll if t_ll > 0 else float("inf")
        row = {
            "операция": "вставка в начало",
            "n": n,
            "list": round(t_list, 6),
            "deque/ll": round(t_ll, 6),
            "во сколько раз": round(ratio, 1),
        }
        results.append(row)
        print(f"{row['операция']:<25} {n:>8} {t_list:>12.6f} {t_ll:>12.6f} {ratio:>14.1f}")

    return results


def save_csv(results: list[dict], path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["операция", "n", "list", "deque/ll", "во сколько раз"])
        writer.writeheader()
        writer.writerows(results)
    print(f"\nРезультаты сохранены в {path}")


if __name__ == "__main__":
    results = run_benchmarks()
    # Путь относительно расположения самого скрипта → всегда data/lab10/bench.csv
    csv_path = Path(__file__).resolve().parents[2] / "data" / "lab10" / "bench.csv"
    save_csv(results, csv_path)