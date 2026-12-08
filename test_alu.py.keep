"""Тесты команды sgn() (этап 4)."""
import unittest

from alu import sgn
from assembler import assemble_source
from interpreter import run_binary


class AluTest(unittest.TestCase):
    """Проверка вычисления знака."""

    def test_sgn_function(self):
        """Функция sgn возвращает -1, 0 или 1."""
        self.assertEqual([sgn(-9), sgn(0), sgn(4)], [-1, 0, 1])

    def test_sgn_command(self):
        """SGN: память[B] = sgn(память[память[C]])."""
        source = "LOAD 1, 50\nLOAD 50, -7\nSGN 2, 1"
        data = run_binary(assemble_source(source))
        self.assertEqual(data[2], -1)


if __name__ == "__main__":
    unittest.main()
