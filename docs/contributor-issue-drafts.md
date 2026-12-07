# Contributor issue drafts

These are drafts only. They are not GitHub issues, and this file does not add labels. Open items were rechecked against `main` at `04a0912`. Sample data in a patch must stay fictional. The author line on new documents is Ryuji Hashimoto (J-PROUT Inc.).

## Done on main

- Describe `etsah ast`, `etsah import`, and `etsah mcp` in `--help`. Done in PR #87 (`04a0912`). `tests/test_cli_help.py` asserts the file and stdin phrases. `cmp -s etsah.py docs/playground/runtime/etsah.py` matches.
- Describe `etsahc` `build`, `find`, `add`, `index`, and `bench` flags. Done in PR #87. The same test asserts those help strings.
- Reject a comma in `etsah guard --allow-net` and `--deny-net`. Done in PR #85. `etsah.py` rejects the comma with exit 2 before the upstream process starts. `tests/test_guard.py` covers it.

## 3. Fail tests when the playground runtime copies drift

**Title:** Test that playground runtime copies match the sources

**Body:**

`docs/playground/runtime/etsah.py`, `etsah_api.py`, and `etsah_import.py` are supposed to be byte-for-byte copies of the files at the repository root. On `75ed7d1`, `cmp -s` matches all three. Nothing in `tests/` fails if they drift.

**Files:** `tests/test_playground.py` or a new `tests/test_playground_copy.py`

**Done when:** the test reads the three pairs and fails if the bytes differ. It passes on current `main`. No source file outside `tests/` needs to change.

**Labels:** `good first issue`, `documentation`

## 4. Reject a comma in `etsah guard` net flags

**Title:** Reject a comma in etsah guard --allow-net and --deny-net

**Body:**

`etsah check --allow-net email,analytics` exits 2 and prints that the flag takes one host. The same check in `etsah.py` runs only when `args.cmd == "check"`. `etsah guard --allow-net` and `--deny-net` are repeatable and do not reject a comma. A host string that contains a comma is not a host. Apply the same rejection before `run_guard`. Do not change how a single host is allowed or denied.

**Files:** `etsah.py` (the `guard` branch in `main` only), `tests/test_checker.py` or `tests/test_guard.py`, `docs/playground/runtime/etsah.py`

**Done when:** `etsah guard --allow-net email,analytics --contract examples/agents/support_reply.etsah -- python3 -c pass` exits 2 with the same error text as `check`, and does not start the upstream command. One host still works. `cmp -s` matches. The suite passes.

**Labels:** `good first issue`, `bug`

## 5. Say Python 3.13 in the English agent quickstart

**Title:** Mention Python 3.13 in the English agent quickstart

**Body:**

`docs/en/agents-quickstart.md` says "Python 3.12 is enough." That is still true, and CI also runs `verify` on 3.13 (`requires-python` is `>=3.12`). Say 3.12 or 3.13, and that there is nothing to install from PyPI. Do not claim GitHub Pages is enabled.

**Files:** `docs/en/agents-quickstart.md`

**Done when:** the opening paragraph names 3.12 and 3.13. The commands in the page still refer to files that exist. No checker change.

**Labels:** `good first issue`, `documentation`

## 6. Say Python 3.13 in the Qiita draft

**Title:** Mention Python 3.13 in the launch-checklist Qiita draft

**Body:**

`docs/launch-checklist.md` section 7, the Qiita draft, says "動かし方。Python 3.12。追加のパッケージはありません。" The Zenn draft in the same file already says 3.12 and 3.13. Make the Qiita sentence match. Do not post the draft anywhere.

**Files:** `docs/launch-checklist.md`

**Done when:** the Qiita "動かし方" sentence names 3.12 and 3.13 and still says there is no extra package. The rest of the draft stays.

**Labels:** `good first issue`, `documentation`

## 7. Say Python 3.13 in `llms.txt`

**Title:** Mention Python 3.13 in llms.txt

**Body:**

`llms.txt` says "Python 3.12, standard library only." CI runs 3.12 and 3.13, and `pyproject.toml` allows `>=3.12`. Say both versions. Keep the sentence that the package is not on PyPI.

**Files:** `llms.txt`

**Done when:** the repository paragraph names 3.12 and 3.13 and still says the package is not on PyPI. No other policy in the file changes.

**Labels:** `good first issue`, `documentation`

## 8. Say on the playground page that Pages is not enabled

**Title:** Say the playground page is a local file

**Body:**

`docs/playground/index.html` sets `canonical` and `og:url` to `https://ryujihashimoto.github.io/etsah/playground/`. That URL returns 404. The repository does not enable GitHub Pages. The page itself runs from a clone. The visible header does not say that. Add one sentence in the header: open this file from a clone; GitHub Pages is not enabled. Do not change Pages settings, and do not remove the canonical URL.

**Files:** `docs/playground/index.html`

**Done when:** the header text says the page is used from a clone and that GitHub Pages is not enabled. The checker in `docs/playground/runtime/` is unchanged.

**Labels:** `good first issue`, `documentation`

## Topics

Current topics on the repository: `agents`, `ai`, `code-generation`, `dsl`, `patterns`, `programming-language`.

Keep those. Consider adding only names that match what the tree does:

- `static-analysis` — `etsah check` accepts or rejects a contract before a run. It is not a theorem prover, so do not add `formal-verification`.
- `mcp` — `etsah mcp`, `etsah guard`, and `etsah approve` are in the tree.
- `python` — the checker is Python 3.12 or 3.13 and the standard library.

Do not add a topic that says the package is on PyPI, that GitHub Pages is enabled, or that this repository is listed in an MCP registry. This file does not change topics.
