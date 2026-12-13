"""Проверки разделения кода и данных."""

import csv
import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from src.assembler import assemble, translate
from src.interpreter import interpret
from src.isa import decode, encode
from src.machine import Machine


def example(name, start, end):
    """Собрать YAML, запустить программу и прочитать фактический CSV."""
    with TemporaryDirectory() as folder:
        binary = Path(folder) / "program.bin"
        dump = Path(folder) / "memory.csv"
        with redirect_stdout(io.StringIO()):
            assemble(Path(f"examples/{name}.yaml"), binary)
        interpret(binary, dump, start, end)
        with dump.open(encoding="utf-8", newline="") as file:
            return {int(row["address"]): int(row["value"])
                    for row in csv.DictReader(file)}


class MachineTest(unittest.TestCase):
    """Проверка двоичных команд и диапазона памяти."""

    def test_round_trip(self):
        """Убедиться, что декодирование восстанавливает все поля."""
        for command in translate(Path("examples/spec.yaml")):
            self.assertEqual(decode(encode(command)), command)

    def test_copy(self):
        """Сравнить оригинал и копию с эталонным массивом."""
        data = example("copy", 10, 22)
        self.assertEqual(list(data), list(range(10, 23)))
        self.assertEqual(list(data.values())[:3], [17, 0, 42])
        self.assertEqual(list(data.values())[-3:], [17, 0, 42])
        self.assertEqual(data[19], 0)

    def test_range(self):
        """Отклонить отрицательные и обратные границы."""
        for start, end in [(-1, 0), (9, 2)]:
            with self.assertRaises(ValueError):
                interpret(Path("x"), Path("y"), start, end)

    def test_binary_errors(self):
        """Проверить пустой файл, обрыв, неизвестный код и свободные биты."""
        for data in [b"", b"abc", bytes(6), bytes.fromhex("2b0000000080")]:
            with self.subTest(data=data), self.assertRaises(ValueError):
                Machine().run(io.BytesIO(data))
