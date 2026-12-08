"""Разбор текста программы на языке ассемблера УВМ."""
from isa import BY_MNEMONIC


class AssemblerError(Exception):
    """Ошибка трансляции программы."""


def field_bounds(field):
    """Вернуть допустимый диапазон [low, high) значений поля."""
    if field.signed:
        half = 1 << (field.width - 1)
        return -half, half
    return 0, 1 << field.width


def check_range(field, value, number):
    """Проверить, что значение помещается в поле."""
    low, high = field_bounds(field)
    if not low <= value < high:
        raise AssemblerError(
            f"Строка {number}: значение {value} поля {field.name} "
            f"вне диапазона [{low}, {high})"
        )


def parse_args(text, number):
    """Преобразовать строку аргументов в список целых чисел."""
    try:
        return [int(item, 0) for item in text.replace(",", " ").split()]
    except ValueError as error:
        raise AssemblerError(f"Строка {number}: {error}") from error


def parse_line(line, number):
    """Разобрать одну строку; вернуть команду или None."""
    text = line.split(";", 1)[0].strip()
    if not text:
        return None
    name, _, rest = text.partition(" ")
    spec = BY_MNEMONIC.get(name.upper())
    if spec is None:
        raise AssemblerError(f"Строка {number}: неизвестная команда {name}")
    args = parse_args(rest, number)
    if len(args) != len(spec.fields):
        raise AssemblerError(f"Строка {number}: неверное число аргументов")
    command = {"mnemonic": spec.mnemonic, "A": spec.opcode}
    for field, value in zip(spec.fields, args):
        check_range(field, value, number)
        command[field.name] = value
    return command


def parse_source(text):
    """Преобразовать текст программы во внутреннее представление."""
    program = []
    for number, line in enumerate(text.splitlines(), start=1):
        command = parse_line(line, number)
        if command is not None:
            program.append(command)
    return program
