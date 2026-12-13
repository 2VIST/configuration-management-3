"""Модель регистров, разреженной памяти данных и выполнение команд."""

from src.isa import LOAD, MAX, READ, SIZE, WRITE, decode

REGISTERS = 128
LAST_ADDRESS = (2**28 - 1) + (2**9 - 1)


class Machine:
    """Состояние одного экземпляра УВМ."""

    def __init__(self):
        """Обнулить регистры и создать пустую память."""
        self.registers = [0] * REGISTERS
        self.memory = {}

    def execute(self, command):
        """Выполнить команду по её полям."""
        code = command["A"]
        b = command["B"]
        c = command["C"]
        reg = self.registers
        if code == LOAD:
            reg[b] = c
        elif code == READ:
            reg[command["D"]] = self.memory.get(reg[c] + b, 0)
        elif code == WRITE:
            self.memory[reg[c]] = reg[b]
        elif code == MAX:
            self.memory[reg[c]] = max(reg[command["D"]], reg[b])
        else:
            raise ValueError(f"Неизвестная операция {code}")

    def run(self, stream):
        """Читать команды из отдельного потока до конца файла."""
        number = 0
        while block := stream.read(SIZE):
            number += 1
            try:
                self.execute(decode(block))
            except ValueError as error:
                raise ValueError(f"Команда {number}: {error}") from error
        if not number:
            raise ValueError("Пустая программа")
