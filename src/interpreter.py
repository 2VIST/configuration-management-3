"""Запуск двоичной программы и выгрузка участка памяти."""

import argparse
import csv
import sys
from pathlib import Path

from src.machine import LAST_ADDRESS, Machine


def interpret(source, output, start, end):
    """Выполнить программу и сохранить указанный диапазон включительно."""
    if not 0 <= start <= end <= LAST_ADDRESS:
        raise ValueError(f"Требуется 0 ≤ начало ≤ конец ≤ {LAST_ADDRESS}")
    if source.resolve() == output.resolve():
        raise ValueError("Нельзя записать дамп поверх программы")
    machine = Machine()
    with source.open("rb") as stream:
        machine.run(stream)
    with output.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["address", "value"])
        for address in range(start, end + 1):
            writer.writerow([address, machine.memory.get(address, 0)])


def main():
    """Принять имя программы, путь CSV и две границы диапазона."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")
    parser.add_argument("program", type=Path, help="машинный код")
    parser.add_argument("dump", type=Path, help="файл CSV")
    parser.add_argument("start", type=int, help="начальный адрес")
    parser.add_argument("end", type=int, help="конечный адрес")
    args = parser.parse_args()
    try:
        interpret(args.program, args.dump, args.start, args.end)
    except (ValueError, OSError) as error:
        print("Ошибка:", error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
