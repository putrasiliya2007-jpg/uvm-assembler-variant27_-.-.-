"""Тесты интерпретатора и операций с памятью (этап 3)."""
import os
import unittest

from assembler import assemble_source
from interpreter import run_binary

PROGRAMS = os.path.join(os.path.dirname(__file__), "..", "programs")


def run_text(text):
    """Ассемблировать и выполнить программу."""
    return run_binary(assemble_source(text))


class InterpreterTest(unittest.TestCase):
    """Проверка команд LOAD, READ и WRITE."""

    def test_load(self):
        """LOAD записывает константу в память."""
        self.assertEqual(run_text("LOAD 10, 42")[10], 42)

    def test_read(self):
        """READ читает по адресу память[C] + B."""
        data = run_text("LOAD 1, 20\nLOAD 22, 7\nREAD 2, 1, 5")
        self.assertEqual(data[5], 7)

    def test_write(self):
        """WRITE пишет по адресу, лежащему в памяти[B]."""
        data = run_text("LOAD 1, 30\nLOAD 2, 9\nWRITE 1, 2")
        self.assertEqual(data[30], 9)

    def test_copy_array(self):
        """Программа копирует массив из пяти элементов."""
        path = os.path.join(PROGRAMS, "copy_array.asm")
        with open(path, encoding="utf-8") as file:
            data = run_text(file.read())
        self.assertEqual(data[200:205], data[100:105])
        self.assertEqual(data[200:205], [11, 12, 13, 14, 15])


if __name__ == "__main__":
    unittest.main()
