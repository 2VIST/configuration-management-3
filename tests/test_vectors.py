"""Сквозная проверка векторных программ."""

import unittest

from src.demo import EXPECTED
from tests.test_machine import example


def vector(memory, start):
    """Получить семь соседних ячеек."""
    return [memory[start + i] for i in range(7)]


class VectorTest(unittest.TestCase):
    """Сравнить CSV с эталоном и максимумами прочитанных операндов."""

    def check_result(self, name):
        """Сверить результат двумя способами."""
        data = example(name, 100, 306)
        x = vector(data, 100)
        y = vector(data, 200)
        result = vector(data, 300)
        self.assertEqual(result, EXPECTED[name])
        self.assertEqual(result, list(map(max, x, y)))

    def test_mixed(self):
        """На разных позициях больше разные операнды."""
        self.check_result("vector1")

    def test_equal(self):
        """Векторы с нулями и совпадающими элементами."""
        self.check_result("vector2")

    def test_limits(self):
        """Проверить предельное 28-битное значение."""
        self.check_result("vector3")
