"""Guard the approved Neruda palette and semantic Beamer block headers."""

from pathlib import Path
import re
import unittest


ROOT = Path(__file__).resolve().parents[1]


class BeamerPaletteTests(unittest.TestCase):
    def test_approved_palette_tokens(self):
        palette = (ROOT / "tex/neruda-palette.sty").read_text(encoding="utf-8")
        self.assertCountEqual(
            re.findall(r"^\\definecolor\{(\w+)\}\{HTML\}\{([A-Fa-f0-9]{6})\}", palette, re.M),
            [
                ("DRAGGONPaper", "F8FAFC"),
                ("DRAGGONInk", "201D30"),
                ("DRAGGONMuted", "554987"),
                ("DRAGGONViolet", "995CD0"),
                ("DRAGGONDeepViolet", "554987"),
                ("DRAGGONBullet", "5549B7"),
                ("DRAGGONGreen", "8EDF5F"),
                ("DRAGGONOrange", "EC7744"),
            ],
        )

    def test_block_headers_use_approved_tokens_directly(self):
        theme = (ROOT / "tex/beamerthemeNeruda.sty").read_text(encoding="utf-8")
        headers = re.findall(
            r"\\setbeamercolor\{(block title(?: example| alerted)?)\}\{([^{}]+)\}",
            theme,
        )
        self.assertCountEqual(
            [(name, frozenset(settings.split(","))) for name, settings in headers],
            [
                ("block title", frozenset(("fg=white", "bg=DRAGGONViolet"))),
                ("block title example", frozenset(("fg=DRAGGONInk", "bg=DRAGGONGreen"))),
                ("block title alerted", frozenset(("fg=white", "bg=DRAGGONOrange"))),
            ],
        )
