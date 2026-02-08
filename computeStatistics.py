#!/usr/bin/env python3
"""
Programming Exercise 1: Compute Statistics

The program shall compute all descriptive statistics from a file containing numbers.
The descriptive statistics are mean, median, mode, standard deviation, and variance.
The results shall be print on a screen and on a file named StatisticsResults.txt
"""

import math
import sys
import time


def main() -> None:
    if len(sys.argv) != 2:
        print("Uso: python computeStatistics.py archivo.txt")
        return

    start = time.perf_counter()
    file_path = sys.argv[1]

    numbers = []
    invalid = 0

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            for line_no, line in enumerate(file, start=1):
                for token in line.split():
                    try:
                        numbers.append(float(token))
                    except ValueError:
                        invalid += 1
                        print(f"Error: '{token}' no es número (línea {line_no}). Se omite.")
    except OSError as exc:
        print(f"Error al abrir archivo: {exc}")
        return

    if not numbers:
        result = "No hay números válidos para calcular estadísticas.\n"
        print(result)
        with open("StatisticsResults.txt", "w", encoding="utf-8") as out:
            out.write(result)
        return

    n = len(numbers)
    total = 0.0
    for value in numbers:
        total += value
    mean = total / n

    sorted_nums = sorted(numbers)
    if n % 2 == 1:
        median = sorted_nums[n // 2]
    else:
        median = (sorted_nums[n // 2 - 1] + sorted_nums[n // 2]) / 2

    freq = {}
    for value in numbers:
        freq[value] = freq.get(value, 0) + 1

    max_count = 0
    mode = None
    tie = False
    for key, count in freq.items():
        if count > max_count:
            max_count = count
            mode = key
            tie = False
        elif count == max_count and count > 1:
            tie = True

    if max_count <= 1 or tie:
        mode_text = "N/A (no hay moda única)"
    else:
        mode_text = str(mode)

    var_sum = 0.0
    for value in numbers:
        diff = value - mean
        var_sum += diff * diff
    variance = var_sum / n
    std_dev = math.sqrt(variance)

    elapsed = time.perf_counter() - start

    output = (
        "Resultados de Estadística\n"
        "------------------------\n"
        f"Valores válidos: {n}\n"
        f"Inválidos omitidos: {invalid}\n\n"
        f"Mean: {mean}\n"
        f"Median: {median}\n"
        f"Mode: {mode_text}\n"
        f"Variance: {variance}\n"
        f"Standard deviation: {std_dev}\n\n"
        f"Elapsed time (seconds): {elapsed:.6f}\n"
    )

    print(output, end="")
    with open("StatisticsResults.txt", "w", encoding="utf-8") as out:
        out.write(output)


if __name__ == "__main__":
    main()
