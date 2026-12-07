"""Contract checks for the landing asset pipeline shipped with the pack.

Stdlib only: parses the manifest, validates the brand hexes and the -vN naming
contract, and asserts the scripts and their offline test are present. It never
calls the image API.
"""

from __future__ import annotations

import re
import tomllib
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
LANDING = REPO / "scripts" / "landing"
VERSIONED = re.compile(r"-v\d+$")
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
BRAND_HEX_KEYS = ("base", "dark", "panel", "elevated", "brand", "brand_text", "brand_deep")


class TestLandingPipeline(unittest.TestCase):
    def test_the_pipeline_and_its_offline_test_ship(self) -> None:
        for name in (
            "_landings.py",
            "landings-gen.py",
            "landings-bg.py",
            "landings-images.py",
            "landings-icons.py",
            "landings-avif.py",
            "landings-optimize.py",
            "landings-svg.py",
            "gen-brand-icons.py",
            "og-share-images.py",
            "landings.toml",
            "requirements.txt",
            "README.md",
            "test_landings.py",
        ):
            self.assertTrue((LANDING / name).is_file(), name)

    def test_the_manifest_has_a_brand_block_with_valid_hexes(self) -> None:
        data = tomllib.loads((LANDING / "landings.toml").read_text())
        self.assertIn("brand", data)
        brand = data["brand"]
        self.assertTrue(brand.get("name"))
        for key in BRAND_HEX_KEYS:
            self.assertRegex(str(brand.get(key, "")), HEX, key)
        self.assertTrue(brand.get("palette"), "brand.palette prose is required")

    def test_the_anchor_is_versioned_and_the_generator_versions_outputs(self) -> None:
        data = tomllib.loads((LANDING / "landings.toml").read_text())
        self.assertRegex(str(data.get("anchor", "")), VERSIONED, "anchor must end -vN")
        pages = data.get("pages") or {}
        self.assertTrue(pages, "at least one page block is required")
        for page, cfg in pages.items():
            self.assertTrue(cfg.get("bands") or cfg.get("cards"), f"{page} declares no asset")
        source = (LANDING / "landings-gen.py").read_text()
        self.assertIn("unversioned", source)
        self.assertIn("-v1", source)

    def test_the_output_paths_are_configurable(self) -> None:
        source = (LANDING / "_landings.py").read_text()
        for env in ("LANDINGS_ROOT", "LANDINGS_ASSETS", "LANDINGS_MANIFEST"):
            self.assertIn(env, source)


if __name__ == "__main__":
    unittest.main()
