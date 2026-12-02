"""Check the review palette and its foreground/background pairs."""

from pathlib import Path
import re
import unittest


PALETTE = Path(__file__).resolve().parents[1] / "tex/neruda-palette.sty"
TOKENS = {
    "DRAGGONPaper": "F8FAFC",
    "DRAGGONInk": "201D30",
    "DRAGGONMuted": "554987",
    "DRAGGONViolet": "995CD0",
    "DRAGGONDeepViolet": "554987",
    "DRAGGONBullet": "5549B7",
    "DRAGGONGreen": "8EDF5F",
    "DRAGGONOrange": "EC7744",
}


def luminance(rgb):
    channels = [int(rgb[index:index + 2], 16) / 255 for index in (0, 2, 4)]
    linear = [value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
              for value in channels]
    return sum(component * weight for component, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


class DesignPreviewTests(unittest.TestCase):
    def test_exact_palette(self):
        definitions = re.findall(r"\\definecolor\{([^}]+)\}\{HTML\}\{([A-F0-9]+)\}", PALETTE.read_text())
        self.assertCountEqual(definitions, TOKENS.items())

    def test_text_contrast(self):
        colors = {**TOKENS, "white": "FFFFFF", "black": "000000"}
        pairs = (
            ("DRAGGONInk", "DRAGGONPaper", 4.5),
            ("DRAGGONInk", "white", 4.5),
            ("DRAGGONMuted", "DRAGGONPaper", 4.5),
            ("DRAGGONMuted", "white", 4.5),
            ("DRAGGONDeepViolet", "DRAGGONPaper", 4.5),
            ("DRAGGONBullet", "DRAGGONPaper", 4.5),
            ("DRAGGONBullet", "white", 4.5),
            ("white", "DRAGGONDeepViolet", 4.5),
            ("white", "DRAGGONDeepViolet", 3.0),
            ("black", "DRAGGONViolet", 4.5),
            ("DRAGGONInk", "DRAGGONGreen", 4.5),
            ("DRAGGONInk", "DRAGGONOrange", 4.5),
        )
        for foreground, background, threshold in pairs:
            with self.subTest(foreground=foreground, background=background, threshold=threshold):
                dark, light = sorted(luminance(colors[token]) for token in (foreground, background))
                self.assertGreaterEqual((light + 0.05) / (dark + 0.05), threshold)
