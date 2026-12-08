"""Тесты тестовой задачи: sgn() над вектором (этап 5)."""
import os
import unittest

from assembler import assemble_source
from interpreter import run_binary

PROGRAMS = os.path.join(os.path.dirname(__file__), "..", "programs")
VECTOR_START = 100
VECTOR_END = 105

EXPECTED = {
    "sgn_vector.asm": [1, -1, 0, 1, -1],
    "example1.asm": [1, 1, 1, 1, 1],
    "example2.asm": [0, 0, 0, 0, 0],
    "example3.asm": [-1, -1, -1, -1, -1],
}


class VectorTest(unittest.TestCase):
    """Результат записывается в исходный вектор."""

    def test_programs(self):
        """Дамп вектора соответствует ожидаемому."""
        for name, expected in EXPECTED.items():
            with open(os.path.join(PROGRAMS, name), encoding="utf-8") as file:
                data = run_binary(assemble_source(file.read()))
            self.assertEqual(data[VECTOR_START:VECTOR_END], expected, name)


if __name__ == "__main__":
    unittest.main()
