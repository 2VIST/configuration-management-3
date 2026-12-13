"""Сборка примеров и проверка дампов памяти."""

import csv
from pathlib import Path

from src.assembler import assemble
from src.interpreter import interpret

EXPECTED = {
    "vector1": [5, 8, 2, 14, 10, 4, 9],
    "vector2": [0, 9, 15, 12, 33, 1, 42],
    "vector3": [268435455, 257, 8, 65536, 1000, 512, 268435455],
}
RESULT = 300


def main():
    """Создать бинарные файлы и проверить семь строк каждого CSV."""
    folder = Path("out")
    folder.mkdir(exist_ok=True)
    for name, expected in EXPECTED.items():
        binary = folder / f"{name}.bin"
        dump = folder / f"{name}.csv"
        assemble(Path("examples") / f"{name}.yaml", binary)
        interpret(binary, dump, RESULT, RESULT + len(expected) - 1)
        with dump.open(encoding="utf-8", newline="") as file:
            rows = list(csv.DictReader(file))
        actual = [int(row["value"]) for row in rows]
        print(f"{dump}: {actual}")
        if actual != expected:
            raise SystemExit(f"Ошибка в {name}, ожидалось {expected}")
    print("Все три вектора проверены.")


if __name__ == "__main__":
    main()
