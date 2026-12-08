"""Тесты машинного кода (этап 2)."""
import os
import unittest

from assembler import assemble_source
from encoder import decode_program

PROGRAMS = os.path.join(os.path.dirname(__file__), "..", "programs")

CASES = (
    ("LOAD 101, 617", [0x4C, 0x19, 0x00, 0x40, 0x9A, 0x00]),
    ("READ 58, 577, 161",
     [0x8E, 0x8E, 0x20, 0x01, 0x80, 0x50, 0x00, 0x00]),
    ("WRITE 816, 452", [0x32, 0xCC, 0x00, 0x00, 0x71, 0x00, 0x00]),
    ("SGN 761, 200", [0x5E, 0xBE, 0x00, 0x00, 0x32, 0x00, 0x00]),
)


class EncoderTest(unittest.TestCase):
    """Сравнение с тестовыми последовательностями спецификации."""

    def test_spec_bytes(self):
        """Каждая команда даёт байты из спецификации."""
        for source, expected in CASES:
            self.assertEqual(list(assemble_source(source)), expected)

    def test_spec_file(self):
        """Файл spec_tests.asm даёт все тестовые последовательности."""
        path = os.path.join(PROGRAMS, "spec_tests.asm")
        with open(path, encoding="utf-8") as file:
            binary = assemble_source(file.read())
        expected = [byte for _, data in CASES for byte in data]
        self.assertEqual(list(binary), expected)

    def test_roundtrip_negative(self):
        """Отрицательная константа восстанавливается при декодировании."""
        command = decode_program(assemble_source("LOAD 5, -8"))[0]
        self.assertEqual(command["C"], -8)


if __name__ == "__main__":
    unittest.main()
