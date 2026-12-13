"""Проверка работы АЛУ."""

import unittest

from tests.test_machine import example


class MaxTest(unittest.TestCase):
    """Проверить оба порядка операндов и равенство."""

    def test_maximum(self):
        """Результат должен попасть в память по адресу из регистра C."""
        self.assertEqual(example("max", 50, 52), {50: 57, 51: 57, 52: 32})
