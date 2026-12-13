"""Проверка полей по примерам на страницах 12 и 13."""

import unittest
from pathlib import Path

from src.assembler import parse, translate

SPEC = Path("examples/spec.yaml")


class AssemblerTest(unittest.TestCase):
    """Перевод исходного текста в записи A, B, C, D."""

    def test_fields(self):
        """Сравнить все четыре команды со спецификацией."""
        self.assertEqual(translate(SPEC), [
            dict(A=43, B=73, C=914),
            dict(A=3, B=265, C=27, D=95),
            dict(A=29, B=12, C=104),
            dict(A=14, B=10, C=47, D=46),
        ])

    def test_invalid(self):
        """Отклонить ошибки структуры, диапазона и типа."""
        rows = [None, {}, dict(op="ADD"), dict(op="LOAD", B=1),
                dict(op="WRITE", B=1, C=2, D=3), dict(op="LOAD", B=128, C=0),
                dict(op="READ", B=512, C=0, D=1), dict(op="LOAD", B=0, C=-1),
                dict(op="LOAD", B=0, C=2**28), dict(op="LOAD", B=True, C=0)]
        for row in rows:
            with self.subTest(row=row), self.assertRaises(ValueError):
                parse(row)
