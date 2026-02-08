#!/usr/bin/env python3
"""
Programming Exercise 3: Count Words

The program shall identify all distinct words and the frequency of them (how many times the word “X” appears in the file).
The results shall be print on a screen and on a file named WordCountResults.txt.
"""

import string
import sys
import time


def main() -> None:
    if len(sys.argv) != 2:
        print("Uso: python wordCount.py archivo.txt")
        return

    start = time.perf_counter()
    file_path = sys.argv[1]

    try:
        with open(file_path, "r", encoding="utf-8") as file:
            text = file.read()
    except OSError as exc:
        print(f"Error al abrir archivo: {exc}")
        return

    # Quitar puntuación (reemplazar por espacio) y pasar a minúsculas
    for ch in string.punctuation:
        text = text.replace(ch, " ")
    text = text.lower()

    freq = {}
    for word in text.split():
        freq[word] = freq.get(word, 0) + 1

    items = list(freq.items())
    # Orden simple: por frecuencia desc y luego palabra asc
    items.sort(key=lambda x: (-x[1], x[0]))

    elapsed = time.perf_counter() - start

    lines = []
    lines.append("Word Count Results")
    lines.append("------------------")
    lines.append(f"Distinct words: {len(items)}\n")
    lines.append("Word\tCount")

    for word, count in items:
        lines.append(f"{word}\t{count}")

    lines.append(f"\nElapsed time (seconds): {elapsed:.6f}")

    output = "\n".join(lines) + "\n"
    print(output, end="")

    with open("WordCountResults.txt", "w", encoding="utf-8") as out:
        out.write(output)


if __name__ == "__main__":
    main()
