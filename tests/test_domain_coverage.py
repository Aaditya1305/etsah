"""Every registered pattern is classified in the finance/legal coverage map."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

import support  # noqa: F401
from etsahc import DEFAULT_REGISTRY, load_registry

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs" / "domain-coverage.md"
EXAMPLES = ROOT / "patterns" / "examples"
_HEADER = {"記号", "業務", "パターン", "統制"}
_LEGEND = {"済", "半", "未"}


def _table_body(text: str) -> list[str]:
    rows: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("|"):
            continue
        if re.fullmatch(r"\|[\s|:-]+\|", stripped):
            continue
        cells = [cell.strip() for cell in stripped.strip("|").split("|")]
        if cells and (cells[0] in _HEADER or cells[0] in _LEGEND):
            continue
        rows.append(stripped)
    return rows


class TestDomainCoverage(unittest.TestCase):
    def test_every_registry_pattern_has_a_table_row(self) -> None:
        rows = _table_body(DOC.read_text(encoding="utf-8"))
        registry = load_registry(DEFAULT_REGISTRY)
        missing = [
            name
            for name in sorted(registry)
            if not any(f"`{name}`" in row for row in rows)
        ]
        self.assertEqual(missing, [], f"patterns missing a table row in {DOC.name}: {missing}")

    def test_done_mark_has_a_labeled_policy_example(self) -> None:
        registry = set(load_registry(DEFAULT_REGISTRY))
        missing: list[str] = []
        for row in _table_body(DOC.read_text(encoding="utf-8")):
            cells = [cell.strip() for cell in row.strip("|").split("|")]
            if "済" not in cells:
                continue
            names = [token for token in re.findall(r"`([^`]+)`", row) if token in registry]
            if not names:
                missing.append(row)
                continue
            for name in names:
                example = EXAMPLES / f"{name}_policy.etsah"
                if not example.is_file():
                    missing.append(name)
        self.assertEqual(missing, [])

    def test_finance_and_legal_sections_exist(self) -> None:
        text = DOC.read_text(encoding="utf-8")
        self.assertIn("## 財務", text)
        self.assertIn("## 法務・コンプライアンス", text)
        self.assertIn("## 完了条件", text)
        self.assertIn("法的助言ではない", text)


if __name__ == "__main__":
    unittest.main()
