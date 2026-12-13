"""Эталонные байты УВМ из методички."""

import io
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from src.assembler import assemble
from src.isa import encode

REFERENCE = bytes.fromhex(
    "6B 52 72 00 00 00 "
    "43 C2 CD 17 00 00 "
    "1D 03 0D 00 00 00 "
    "8E E2 E5 02 00 00"
)


class BinaryTest(unittest.TestCase):
    """Сравнение выходного файла с эталоном."""

    def test_reference(self):
        """Сравнить все 24 байта и количество команд."""
        with TemporaryDirectory() as folder:
            target = Path(folder) / "spec.bin"
            stream = io.StringIO()
            with redirect_stdout(stream):
                assemble(Path("examples/spec.yaml"), target, True)
            self.assertEqual(target.read_bytes(), REFERENCE)
            self.assertIn("Число команд: 4", stream.getvalue())
            self.assertIn("0x6B, 0x52, 0x72", stream.getvalue())

    def test_high_bit(self):
        """Старший бит константы должен попасть в шестой байт."""
        data = encode(dict(A=43, B=0, C=1 << 27))
        self.assertEqual(data, bytes.fromhex("2B 00 00 00 00 01"))

    def test_same_file(self):
        """Защитить текст программы от перезаписи."""
        source = Path("examples/spec.yaml")
        with self.assertRaises(ValueError):
            assemble(source, source)
