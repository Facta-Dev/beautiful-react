"""Contract checks for the product sheet example.

The example is the pack's reference for the bottom-sheet modal and the modal
hero key-art. These checks are offline: they read the example and the landing
manifest and assert the rel / 10:4 / card-key contracts without running a
browser or the image API.
"""

from __future__ import annotations

import re
import tomllib
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LANDING = REPO / "scripts" / "landing"
EXAMPLE = REPO / "examples" / "product-sheet.md"
VERSIONED = re.compile(r"-v\d+$")


class TestProductSheetExample(unittest.TestCase):
    def test_external_cta_anchors_carry_rel_noopener(self) -> None:
        text = EXAMPLE.read_text(encoding="utf-8")
        self.assertIn('rel="noopener noreferrer"', text)
        self.assertIn('target="_blank"', text)
        self.assertGreaterEqual(
            text.count('rel="noopener noreferrer"'),
            text.count('target="_blank"'),
            "every target=_blank anchor must carry rel=noopener noreferrer",
        )

    def test_sheet_banner_uses_a_native_10_4_aspect(self) -> None:
        text = EXAMPLE.read_text(encoding="utf-8")
        self.assertIn("aspect-[10/4]", text)
        self.assertIn("1200", text)
        self.assertIn("480", text)

    def test_every_landing_card_key_has_a_matching_modal_copy_block(self) -> None:
        data = tomllib.loads((LANDING / "landings.toml").read_text(encoding="utf-8"))
        cards = (data.get("pages") or {}).get("landing", {}).get("cards") or {}
        base = sorted(VERSIONED.sub("", name) for name in cards)
        self.assertTrue(base, "landings.toml declares no landing cards")
        text = EXAMPLE.read_text(encoding="utf-8")
        for key in base:
            self.assertIn(
                key,
                text,
                f"no modal.{key} copy block for landing card {key!r}",
            )


if __name__ == "__main__":
    unittest.main()
