"""Разбор программы YAML и запуск ассемблера."""

import argparse
import sys
from pathlib import Path

import yaml

from src.isa import CODES, FIELDS, WIDTHS


def parse(row):
    """Проверить поля команды и сформировать словарь с кодом A."""
    if not isinstance(row, dict) or not isinstance(row.get("op"), str):
        raise ValueError("Нужен словарь с полем op")
    name = row["op"].upper()
    if name not in CODES:
        raise ValueError(f"Неизвестная команда {name}")
    code = CODES[name]
    widths = WIDTHS[code]
    keys = FIELDS[:len(widths)]
    if set(row) != {"op", *keys}:
        raise ValueError(f"{name}: ожидаются поля {', '.join(keys)}")
    result = {"A": code}
    for key, width in zip(keys, widths):
        value = row[key]
        limit = 1 << width
        if type(value) is not int or not 0 <= value < limit:
            raise ValueError(f"{key}: нужно целое от 0 до {limit - 1}")
        result[key] = value
    return result


def translate(path):
    """Прочитать непустой список команд и указать номера ошибок."""
    rows = yaml.safe_load(path.read_text(encoding="utf-8-sig"))
    if not isinstance(rows, list) or not rows:
        raise ValueError("Ожидается непустой список команд YAML")
    commands = []
    for number, row in enumerate(rows, 1):
        try:
            commands.append(parse(row))
        except ValueError as error:
            raise ValueError(f"Команда {number}: {error}") from error
    return commands


def show_fields(command):
    """Напечатать промежуточную запись по образцу спецификации."""
    fields = ", ".join(f"{key}={value}" for key, value in command.items())
    print(f"({fields})")


def assemble(source, output, test=False):
    """Показать поля команд до формирования двоичного файла."""
    commands = translate(source)
    if test:
        for command in commands:
            show_fields(command)


def main():
    """Получить два пути и флаг тестового режима."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")
    parser.add_argument("source", type=Path, help="программа YAML")
    parser.add_argument("output", type=Path, help="двоичный файл")
    parser.add_argument("--test", action="store_true", help="вывод теста")
    args = parser.parse_args()
    try:
        assemble(args.source, args.output, args.test)
    except (ValueError, OSError, yaml.YAMLError) as error:
        print("Ошибка:", error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
