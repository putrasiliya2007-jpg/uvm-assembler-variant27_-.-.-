"""Тесты разбора ассемблера (этап 1)."""
import unittest

from asm_parser import AssemblerError, parse_source


class ParserTest(unittest.TestCase):
    """Проверка внутреннего представления команд."""

    def test_load(self):
        """LOAD из спецификации: A=12, B=101, C=617."""
        command = parse_source("LOAD 101, 617")[0]
        self.assertEqual(
            (command["A"], command["B"], command["C"]), (12, 101, 617))

    def test_read(self):
        """READ из спецификации: A=14, B=58, C=577, D=161."""
        command = parse_source("READ 58, 577, 161")[0]
        fields = (command["A"], command["B"], command["C"], command["D"])
        self.assertEqual(fields, (14, 58, 577, 161))

    def test_write(self):
        """WRITE из спецификации: A=50, B=816, C=452."""
        command = parse_source("WRITE 816, 452")[0]
        fields = (command["A"], command["B"], command["C"])
        self.assertEqual(fields, (50, 816, 452))

    def test_sgn(self):
        """SGN из спецификации: A=30, B=761, C=200."""
        command = parse_source("SGN 761, 200")[0]
        fields = (command["A"], command["B"], command["C"])
        self.assertEqual(fields, (30, 761, 200))

    def test_comments_and_blank_lines(self):
        """Комментарии и пустые строки пропускаются."""
        self.assertEqual(len(parse_source("; text\n\nLOAD 1, 2 ; x")), 1)

    def test_errors(self):
        """Ошибочные строки приводят к исключению."""
        for text in ("NOP 1", "LOAD 1", "LOAD 1, 99999"):
            with self.assertRaises(AssemblerError):
                parse_source(text)


if __name__ == "__main__":
    unittest.main()
