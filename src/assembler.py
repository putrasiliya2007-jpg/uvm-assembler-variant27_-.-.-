"""Консольный ассемблер УВМ."""
import argparse
import sys

from asm_parser import AssemblerError, parse_source


def format_fields(command):
    """Представить поля команды в виде строки A=..., B=..."""
    names = [key for key in command if key != "mnemonic"]
    return ", ".join(f"{name}={command[name]}" for name in names)


def build_parser():
    """Создать разборщик аргументов командной строки."""
    parser = argparse.ArgumentParser(description="Ассемблер УВМ")
    parser.add_argument("source", help="исходный файл с программой")
    parser.add_argument("output", help="двоичный файл-результат")
    parser.add_argument("--test", action="store_true",
                        help="режим тестирования")
    return parser


def main(argv=None):
    """Точка входа ассемблера."""
    args = build_parser().parse_args(argv)
    with open(args.source, encoding="utf-8") as file:
        try:
            program = parse_source(file.read())
        except AssemblerError as error:
            sys.exit(str(error))
    if args.test:
        for command in program:
            print(format_fields(command))


if __name__ == "__main__":
    main()
