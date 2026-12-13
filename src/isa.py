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


def decode(block):
    """Извлечь поля и проверить свободные биты машинного слова."""
    if len(block) != SIZE:
        raise ValueError("Неполная команда, требуется 6 байт")
    word = int.from_bytes(block, "little")
    code = word & ((1 << OP_BITS) - 1)
    if code not in WIDTHS:
        raise ValueError(f"Неизвестный код операции {code}")
    result = {"A": code}
    word >>= OP_BITS
    for field, width in zip(FIELDS, WIDTHS[code]):
        result[field] = word & ((1 << width) - 1)
        word >>= width
    if word:
        raise ValueError("Ненулевые резервные биты")
    return result
