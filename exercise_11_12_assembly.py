"""Recursive assembly-line scheduling for two or three lines."""

from functools import lru_cache
import random


def fastest_route(stations, transfers, entry, exit_cost):
    """Return minimum time and zero-based line at each station.

    transfers[source][destination][j] is the cost to switch after station j.
    All lines must have the same nonzero number of stations.
    """
    line_count = len(stations)
    if line_count not in (2, 3) or not stations[0]:
        raise ValueError("Expected two or three non-empty assembly lines")
    count = len(stations[0])
    if (any(len(line) != count for line in stations)
            or len(entry) != line_count or len(exit_cost) != line_count
            or len(transfers) != line_count
            or any(len(row) != line_count for row in transfers)
            or any(len(costs) != count - 1 for row in transfers for costs in row)):
        raise ValueError("Inconsistent input dimensions")

    @lru_cache(maxsize=None)
    def best(line, station):
        if station == 0:
            return entry[line] + stations[line][0], (line,)
        choices = []
        for previous in range(line_count):
            time, path = best(previous, station - 1)
            switch = 0 if previous == line else transfers[previous][line][station - 1]
            choices.append((time + switch + stations[line][station], path + (line,)))
        return min(choices)

    return min((best(line, count - 1)[0] + exit_cost[line], best(line, count - 1)[1])
               for line in range(line_count))


def generate_problem(line_count, station_count=20, seed=42):
    rng = random.Random(seed)
    stations = [[rng.randint(1, 20) for _ in range(station_count)] for _ in range(line_count)]
    transfers = [[[rng.randint(1, 10) for _ in range(station_count - 1)]
                  for _ in range(line_count)] for _ in range(line_count)]
    entry = [rng.randint(1, 10) for _ in range(line_count)]
    exit_cost = [rng.randint(1, 10) for _ in range(line_count)]
    return stations, transfers, entry, exit_cost


if __name__ == "__main__":
    for lines in (2, 3):
        problem = generate_problem(lines)
        time, route = fastest_route(*problem)
        print(f"{lines} lines: minimum time {time}; route: {[line + 1 for line in route]}")
        print(f"Input: stations={problem[0]}, transfers={problem[1]}, entry={problem[2]}, exit={problem[3]}")
