import csv
from statistics import median
from time import perf_counter

from algorithmic_package.generators import (
    generate_almost_sorted,
    generate_duplicates,
    generate_random,
    generate_reversed,
    generate_sorted,
)
from algorithmic_package.sorting import heap_sort, insertion_sort


def measure_time(sort_func, data: list, repeats: int = 5) -> float:
    '''Measure median sorting time in milliseconds'''

    times = []
    for i in range(repeats):
        data_copy = data.copy()

        start = perf_counter()
        sort_func(data_copy)
        end = perf_counter()

        times.append((end - start) * 1000)

    return median(times)


def benchmark() -> None:
    '''Compare sorting algorithms and save results to CSV'''

    sorts = [insertion_sort, heap_sort]
    generators = [generate_random, generate_sorted, generate_reversed,
                  generate_almost_sorted, generate_duplicates]
    sizes = [100, 1000, 10000]

    with open("benchmark.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Algorithm", "Generator", "Size", "Time (ms)"])

        for size in sizes:

            for generator in generators:
                data = generator(size, seed=42)

                for sort in sorts:
                    sorting_time = measure_time(sort, data)

                    writer.writerow([sort.__name__, generator.__name__, size,sorting_time])

                    print(sort.__name__, generator.__name__, size, sorting_time)


if __name__ == "__main__":
    benchmark()