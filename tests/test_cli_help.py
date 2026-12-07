"""The CLI help text names what each positional argument and option is for."""
from __future__ import annotations

import subprocess
import sys
import unittest

from support import ROOT


def _help(*argv: str) -> str:
    proc = subprocess.run(
        [sys.executable, *argv, "--help"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    if proc.returncode != 0:
        raise AssertionError(proc.stderr)
    return proc.stdout


class EtsahHelpTests(unittest.TestCase):
    def test_ast_import_and_mcp_help(self) -> None:
        script = str(ROOT / "etsah.py")
        cases = {
            ("ast",): "path to the .etsah file",
            ("import", "mcp"): "MCP tools/list JSON document",
            ("import", "openai"): "OpenAI function-calling tool JSON",
            ("mcp",): "newline-delimited JSON-RPC",
        }
        for argv, phrase in cases.items():
            with self.subTest(argv=argv):
                self.assertIn(phrase, _help(script, *argv))

    def test_etsahc_help(self) -> None:
        script = str(ROOT / "patterns" / "etsahc.py")
        cases = {
            ("build",): "app spec (.etsah)",
            ("find",): "text to search for",
            ("add",): "pattern manifest JSON",
            ("index",): "directory containing the pattern manifests",
            ("bench",): "benchmark JSON report",
        }
        for argv, phrase in cases.items():
            with self.subTest(argv=argv):
                self.assertIn(phrase, _help(script, *argv))


if __name__ == "__main__":
    unittest.main()
