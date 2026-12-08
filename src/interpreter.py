"""Интерпретатор УВМ."""
import argparse
import json
import sys

from asm_parser import AssemblerError
from alu import sgn
from encoder import decode_program
from isa import DATA_MEMORY_SIZE, LOAD, READ, WRITE, SGN, ZERO


class MachineError(Exception):
    """Ошибка выполнения программы."""


class Machine:
    """Учебная виртуальная машина с раздельной памятью."""

    def __init__(self, program):
        """Создать машину с памятью команд и памятью данных."""
        self.code = list(program)
        self.data = [0] * DATA_MEMORY_SIZE
        self.handlers = {
            LOAD: self.op_load,
            READ: self.op_read,
            WRITE: self.op_write,
            SGN: self.op_sgn,
        }

    def read_cell(self, address):
        """Прочитать ячейку памяти данных."""
        if not ZERO <= address < DATA_MEMORY_SIZE:
            raise MachineError(f"Адрес {address} вне памяти данных")
        return self.data[address]

    def write_cell(self, address, value):
        """Записать значение в ячейку памяти данных."""
        self.read_cell(address)
        self.data[address] = value

    def op_load(self, command):
        """Загрузка константы: память[B] = C."""
        self.write_cell(command["B"], command["C"])

    def op_read(self, command):
        """Чтение: память[D] = память[память[C] + B]."""
        source = self.read_cell(command["C"]) + command["B"]
        self.write_cell(command["D"], self.read_cell(source))

    def op_write(self, command):
        """Запись: память[память[B]] = память[C]."""
        target = self.read_cell(command["B"])
        self.write_cell(target, self.read_cell(command["C"]))

    def op_sgn(self, command):
        """Унарная операция: память[B] = sgn(память[память[C]])."""
        operand = self.read_cell(self.read_cell(command["C"]))
        self.write_cell(command["B"], sgn(operand))

    def run(self):
        """Выполнить все команды программы."""
        for command in self.code:
            self.handlers[command["A"]](command)


def run_binary(binary):
    """Выполнить двоичную программу и вернуть память данных."""
    machine = Machine(decode_program(binary))
    machine.run()
    return machine.data


def dump_memory(data, start, end):
    """Сформировать дамп памяти в диапазоне [start, end)."""
    return {
        "start": start,
        "end": end,
        "memory": {str(a): data[a] for a in range(start, end)},
    }


def build_parser():
    """Создать разборщик аргументов командной строки."""
    parser = argparse.ArgumentParser(description="Интерпретатор УВМ")
    parser.add_argument("program", help="двоичный файл программы")
    parser.add_argument("dump", help="файл дампа памяти (JSON)")
    parser.add_argument("start", type=int, help="начало диапазона")
    parser.add_argument("end", type=int, help="конец диапазона (не вкл.)")
    return parser


def main(argv=None):
    """Точка входа интерпретатора."""
    args = build_parser().parse_args(argv)
    with open(args.program, "rb") as file:
        binary = file.read()
    try:
        data = run_binary(binary)
    except (AssemblerError, MachineError) as error:
        sys.exit(str(error))
    with open(args.dump, "w", encoding="utf-8") as file:
        json.dump(dump_memory(data, args.start, args.end), file, indent=2)


if __name__ == "__main__":
    main()
