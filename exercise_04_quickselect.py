"""Randomized three-way QuickSelect and a reproducible timing experiment."""

import argparse
from pathlib import Path
import random
import statistics
import time

from exercise_03_quicksort import partition, save_results


def quickselect(values, rank, rng=None):
    """Return the value at zero-based rank in sorted order, modifying the list."""
    if not 0 <= rank < len(values):
        raise ValueError("rank must identify an element of the list")
    rng = rng if rng is not None else random.Random()
    left, right = 0, len(values) - 1
    while left <= right:
        lower, upper = partition(values, left, right, rng)
        if rank < lower:
            right = lower - 1
        elif rank > upper:
            left = upper + 1
        else:
            return values[rank]
    raise AssertionError("unreachable partition state")


def run_benchmark(repetitions, output_dir):
    data_rng = random.Random(2026)
    pivot_rng = random.Random(2028)
    rows = []
    for size in range(25, 1001, 25):
        samples = []
        for _ in range(repetitions):
            source = [data_rng.randrange(1_000_000) for _ in range(size)]
            rank = data_rng.randrange(size)
            expected = sorted(source)[rank]
            start = time.perf_counter_ns()
            selected = quickselect(source, rank, pivot_rng)
            elapsed = time.perf_counter_ns() - start
            if selected != expected:
                raise AssertionError("QuickSelect returned an incorrect element")
            samples.append(elapsed / 1_000_000_000)
        rows.append((size, statistics.median(samples), repetitions))
    save_results(rows, output_dir, "quickselect", "QuickSelect execution time")
    print(f"Saved measurements and chart to {output_dir}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repetitions", type=int, default=20)
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    if args.repetitions < 1:
        parser.error("--repetitions must be positive")
    run_benchmark(args.repetitions, args.output_dir)
