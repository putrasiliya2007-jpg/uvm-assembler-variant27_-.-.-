"""Спецификация команд УВМ (вариант 27)."""
from collections import namedtuple

OPCODE_BITS = 6
OPCODE_MASK = (1 << OPCODE_BITS) - 1
DATA_MEMORY_SIZE = 1 << 16
ZERO = 0

LOAD = 12
READ = 14
WRITE = 50
SGN = 30

Field = namedtuple("Field", "name width signed")
Spec = namedtuple("Spec", "mnemonic opcode size fields")

SPECS = (
    Spec("LOAD", LOAD, 6, (
        Field("B", 24, False),
        Field("C", 16, True),
    )),
    Spec("READ", READ, 8, (
        Field("B", 9, False),
        Field("C", 24, False),
        Field("D", 24, False),
    )),
    Spec("WRITE", WRITE, 7, (
        Field("B", 24, False),
        Field("C", 24, False),
    )),
    Spec("SGN", SGN, 7, (
        Field("B", 24, False),
        Field("C", 24, False),
    )),
)

BY_MNEMONIC = {spec.mnemonic: spec for spec in SPECS}
BY_OPCODE = {spec.opcode: spec for spec in SPECS}
