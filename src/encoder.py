"""Преобразование команд УВМ в машинный код и обратно."""
from asm_parser import AssemblerError
from isa import BY_OPCODE, OPCODE_BITS, OPCODE_MASK

BYTE_ORDER = "little"


def mask(width):
    """Битовая маска заданной ширины."""
    return (1 << width) - 1


def encode(command):
    """Закодировать команду в последовательность байтов."""
    spec = BY_OPCODE[command["A"]]
    value = spec.opcode
    shift = OPCODE_BITS
    for field in spec.fields:
        value |= (command[field.name] & mask(field.width)) << shift
        shift += field.width
    return value.to_bytes(spec.size, BYTE_ORDER)


def from_unsigned(value, field):
    """Восстановить знак поля из дополнительного кода."""
    if field.signed and value >> (field.width - 1):
        return value - (1 << field.width)
    return value


def decode_command(data, position):
    """Декодировать команду; вернуть (команда, размер в байтах)."""
    opcode = data[position] & OPCODE_MASK
    spec = BY_OPCODE.get(opcode)
    if spec is None:
        raise AssemblerError(f"Неизвестный код операции: {opcode}")
    chunk = data[position:position + spec.size]
    if len(chunk) != spec.size:
        raise AssemblerError("Неполная команда в конце файла")
    value = int.from_bytes(chunk, BYTE_ORDER)
    command = {"mnemonic": spec.mnemonic, "A": opcode}
    shift = OPCODE_BITS
    for field in spec.fields:
        raw = (value >> shift) & mask(field.width)
        command[field.name] = from_unsigned(raw, field)
        shift += field.width
    return command, spec.size


def decode_program(binary):
    """Декодировать весь двоичный файл в список команд."""
    program = []
    position = 0
    while position < len(binary):
        command, size = decode_command(binary, position)
        program.append(command)
        position += size
    return program
