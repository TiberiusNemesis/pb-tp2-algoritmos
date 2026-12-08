"""Randomized three-way QuickSort and a reproducible timing experiment."""

import argparse
import csv
from pathlib import Path
import random
import statistics
import time


def partition(values, left, right, rng):
    """Group a closed interval into values smaller, equal to and larger than a pivot."""
    pivot = values[rng.randint(left, right)]
    lower, index, upper = left, left, right
    while index <= upper:
        if values[index] < pivot:
            values[lower], values[index] = values[index], values[lower]
            lower += 1
            index += 1
        elif values[index] > pivot:
            values[index], values[upper] = values[upper], values[index]
            upper -= 1
        else:
            index += 1
    return lower, upper


def quicksort(values, rng=None):
    """Sort values in place and return the same list."""
    rng = rng if rng is not None else random.Random()

    def sort_interval(left, right):
        while left < right:
            # Equal values are already in their final region after partitioning.
            lower, upper = partition(values, left, right, rng)
            # Recurse into the smaller region and iterate over the larger one.
            # This bounds the call stack even for consistently poor pivots.
            if lower - left < right - upper:
                sort_interval(left, lower - 1)
                left = upper + 1
            else:
                sort_interval(upper + 1, right)
                right = lower - 1

    sort_interval(0, len(values) - 1)
    return values


def save_results(rows, output_dir, name, title):
    """Write exact measurements and a self-contained SVG line chart."""
    output_dir.mkdir(parents=True, exist_ok=True)
    with (output_dir / f"{name}.csv").open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(("size", "median_seconds", "repetitions"))
        writer.writerows(rows)

    width, height = 900, 520
    left, top, right, bottom = 90, 60, 860, 440
    maximum = max(row[1] for row in rows) or 1.0
    points = " ".join(
        f"{left + (size - 25) / 975 * (right - left):.2f},"
        f"{bottom - seconds / maximum * (bottom - top):.2f}"
        for size, seconds, _ in rows
    )
    ticks = []
    for fraction in (0, 0.25, 0.5, 0.75, 1):
        y = bottom - fraction * (bottom - top)
        x = left + fraction * (right - left)
        ticks.append(f'<line x1="{left}" y1="{y}" x2="{right}" y2="{y}" stroke="#ddd"/>')
        ticks.append(f'<text x="{left - 8}" y="{y + 5}" text-anchor="end">{fraction * maximum * 1000:.3f}</text>')
        ticks.append(f'<text x="{x}" y="{bottom + 23}" text-anchor="middle">{25 + fraction * 975:.0f}</text>')
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">'
        '<rect width="100%" height="100%" fill="white"/>'
        '<g font-family="sans-serif" font-size="13" fill="#222">'
        f'<text x="450" y="30" text-anchor="middle" font-size="20">{title}</text>'
        + "".join(ticks)
        + f'<line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#222"/>'
        + f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#222"/>'
        + f'<polyline points="{points}" fill="none" stroke="#1769aa" stroke-width="2"/>'
        + '<text x="475" y="495" text-anchor="middle">List size</text>'
        + '<text x="20" y="250" text-anchor="middle" transform="rotate(-90 20 250)">Median time (ms)</text>'
        + '</g></svg>'
    )
    (output_dir / f"{name}.svg").write_text(svg, encoding="utf-8")


def run_benchmark(repetitions, output_dir):
    data_rng = random.Random(2026)
    pivot_rng = random.Random(2027)
    rows = []
    for size in range(25, 1001, 25):
        samples = []
        for _ in range(repetitions):
            source = [data_rng.randrange(1_000_000) for _ in range(size)]
            expected = sorted(source)
            start = time.perf_counter_ns()
            quicksort(source, pivot_rng)
            elapsed = time.perf_counter_ns() - start
            if source != expected:
                raise AssertionError("QuickSort returned an incorrect ordering")
            samples.append(elapsed / 1_000_000_000)
        rows.append((size, statistics.median(samples), repetitions))
    save_results(rows, output_dir, "quicksort", "QuickSort execution time")
    print(f"Saved measurements and chart to {output_dir}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repetitions", type=int, default=20)
    parser.add_argument("--output-dir", type=Path, default=Path("results"))
    args = parser.parse_args()
    if args.repetitions < 1:
        parser.error("--repetitions must be positive")
    run_benchmark(args.repetitions, args.output_dir)
