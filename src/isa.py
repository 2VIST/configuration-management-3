"""Коды операций и ширина полей B, C, D в битах."""

LOAD = 43
READ = 3
WRITE = 29
MAX = 14
CODES = {"LOAD": LOAD, "READ": READ, "WRITE": WRITE, "MAX": MAX}
WIDTHS = {
    LOAD: (7, 28),
    READ: (9, 7, 7),
    WRITE: (7, 7),
    MAX: (7, 7, 7),
}
FIELDS = "BCD"
OP_BITS = 6
SIZE = 6


def encode(command):
    """Упаковать проверенную запись в шесть байт, младший байт первым."""
    word = command["A"]
    shift = OP_BITS
    for field, width in zip(FIELDS, WIDTHS[command["A"]]):
        word |= command[field] << shift
        shift += width
    return word.to_bytes(SIZE, "little")
