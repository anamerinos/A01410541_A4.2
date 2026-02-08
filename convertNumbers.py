#!/usr/bin/env python3
"""
Programming Exercise 2: Number Converter

The program shall convert the numbers to binary and hexadecimal base.
The results shall be print on a screen and on a file named ConvertionResults.txt.
"""

import sys
import time

HEX_DIGITS = "0123456789ABCDEF"


def to_base(number: int, base: int) -> str:
    if number == 0:
        return "0"

    sign = ""
    n = number
    if n < 0:
        sign = "-"
        n = -n

    digits = []
    while n > 0:
        remainder = n % base
        digits.append(HEX_DIGITS[remainder])
        n //= base

    digits.reverse()
    return sign + "".join(digits)


def main() -> None:
    if len(sys.argv) != 2:
        print("Uso: python convertNumbers.py archivo.txt")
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
                        # Solo enteros
                        if "." in token:
                            val = float(token)
                            if not val.is_integer():
                                raise ValueError
                            numbers.append(int(val))
                        else:
                            numbers.append(int(token))
                    except ValueError:
                        invalid += 1
                        print(f"Error: '{token}' no es entero (línea {line_no}). Se omite.")
    except OSError as exc:
        print(f"Error al abrir archivo: {exc}")
        return

    lines = []
    lines.append("Conversion Results")
    lines.append("------------------")
    lines.append(f"Valid items: {len(numbers)}")
    lines.append(f"Invalid items skipped: {invalid}\n")
    lines.append("Number\tBinary\tHex")

    for num in numbers:
        binary = to_base(num, 2)
        hexa = to_base(num, 16)
        lines.append(f"{num}\t{binary}\t{hexa}")

    elapsed = time.perf_counter() - start
    lines.append(f"\nElapsed time (seconds): {elapsed:.6f}")

    output = "\n".join(lines) + "\n"
    print(output, end="")

    with open("ConvertionResults.txt", "w", encoding="utf-8") as out:
        out.write(output)


if __name__ == "__main__":
    main()
