"""Every registered pattern is classified in the finance/legal coverage map."""
from __future__ import annotations

import unittest
from pathlib import Path

import support  # noqa: F401
from etsahc import DEFAULT_REGISTRY, load_registry

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "domain-coverage.md"


class TestDomainCoverage(unittest.TestCase):
    def test_every_registry_pattern_is_classified(self) -> None:
        text = DOC.read_text(encoding="utf-8")
        registry = load_registry(DEFAULT_REGISTRY)
        missing = [name for name in sorted(registry) if f"`{name}`" not in text]
        self.assertEqual(missing, [], f"patterns missing from {DOC.name}: {missing}")

    def test_finance_and_legal_sections_exist(self) -> None:
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("## 財務", text)
        self.assertIn("## 法務・コンプライアンス", text)
        self.assertIn("## 完了条件", text)
        self.assertIn("法的助言ではない", text)


if __name__ == "__main__":
    unittest.main()
