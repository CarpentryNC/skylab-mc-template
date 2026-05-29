"""
Unit tests for vault-cross-link-resolver.

Run from the resolver directory:
    uv run python -m pytest tests/
    uv run python tests/test_resolver.py    # standalone

Covers:
  - Markdown-context-aware parsing (code fences, inline backticks, table escapes)
  - Token grammar variants
  - Frontmatter token extraction (mc_refs/atlas_refs + wikilink wrappers)
  - Vault index build + resolution
"""

from __future__ import annotations

import sys
import tempfile
from pathlib import Path

# Allow running as a standalone script (uv run tests/test_resolver.py).
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from resolver import (  # noqa: E402
    build_vault_index,
    extract_tokens_from_frontmatter,
    extract_tokens_from_text,
    resolve_token_match,
    scan_note,
    split_frontmatter,
    strip_inline_code,
)


# ---------- parser tests ----------


def test_strip_inline_code_basic():
    inp = "Hello `MC-REQ-184` world"
    out = strip_inline_code(inp)
    assert len(out) == len(inp), f"length mismatch: in={len(inp)}, out={len(out)}"
    assert out.startswith("Hello ") and out.endswith(" world")
    assert "MC-REQ-184" not in out
    middle = out[len("Hello "):-len(" world")]
    assert middle == " " * len(middle), f"middle should be all spaces, got: {middle!r}"


def test_strip_inline_code_multiple_pairs():
    inp = "a `b` c `d` e"
    out = strip_inline_code(inp)
    assert len(out) == len(inp)
    assert "b" not in out and "d" not in out
    assert "a" in out and "c" in out and "e" in out
    assert out.replace(" ", "") == "ace"


def test_no_token_in_inline_code():
    # Documentation example: should NOT extract the token.
    text = "Documentation: use the `MC-REQ-184` token form."
    matches = extract_tokens_from_text(text, Path("test.md"))
    assert len(matches) == 0, f"got: {[m.token.value for m in matches]}"


def test_token_in_plain_text():
    text = "See MC-REQ-184 for details."
    matches = extract_tokens_from_text(text, Path("test.md"))
    assert len(matches) == 1
    assert matches[0].token.value == "MC-REQ-184"
    assert matches[0].token.kind == "id"


def test_code_fence_skips_tokens():
    text = "\n".join(
        [
            "plain MC-REQ-184 here",
            "```",
            "hidden MC-REQ-185 in fence",
            "```",
            "plain MC-REQ-186 again",
        ]
    )
    matches = extract_tokens_from_text(text, Path("test.md"))
    found = sorted(m.token.value for m in matches)
    assert "MC-REQ-184" in found
    assert "MC-REQ-186" in found
    assert "MC-REQ-185" not in found, "code-fence content should not be parsed"


def test_dataviewjs_fence_skipped():
    text = "\n".join(
        [
            "```dataviewjs",
            "const xs = dv.pages(`MC-REQ-999`);",
            "```",
            "visible MC-REQ-184",
        ]
    )
    matches = extract_tokens_from_text(text, Path("test.md"))
    found = [m.token.value for m in matches]
    assert "MC-REQ-999" not in found
    assert "MC-REQ-184" in found


def test_tilde_fence_skipped():
    text = "\n".join(
        [
            "~~~",
            "MC-REQ-999 inside tilde fence",
            "~~~",
            "MC-REQ-184 outside",
        ]
    )
    matches = extract_tokens_from_text(text, Path("test.md"))
    found = [m.token.value for m in matches]
    assert "MC-REQ-999" not in found
    assert "MC-REQ-184" in found


def test_calendar_date_token():
    text = "Logged on Calendar://2026-05-29 for the meeting."
    matches = extract_tokens_from_text(text, Path("test.md"))
    cal_dates = [m for m in matches if m.token.kind == "calendar-date"]
    assert len(cal_dates) == 1
    assert cal_dates[0].token.value == "2026-05-29"


def test_atlas_path_body_token():
    text = "References Atlas://People/Network/Rachel here."
    matches = extract_tokens_from_text(text, Path("test.md"))
    atlas = [m for m in matches if m.token.kind == "atlas-path"]
    assert len(atlas) == 1
    assert atlas[0].token.value == "People/Network/Rachel"


def test_all_mc_token_kinds():
    text = "Refs: MC-INIT-029, MC-REQ-184, MC-KB-039, MC-REVIEW-024, MC-AGENT-001, MC-OWNER-001, MC-ASSIGNEE-001."
    matches = extract_tokens_from_text(text, Path("test.md"))
    found = sorted(m.token.value for m in matches if m.token.kind == "id")
    assert found == sorted(
        [
            "MC-INIT-029",
            "MC-REQ-184",
            "MC-KB-039",
            "MC-REVIEW-024",
            "MC-AGENT-001",
            "MC-OWNER-001",
            "MC-ASSIGNEE-001",
        ]
    )


# ---------- frontmatter tests ----------


def test_frontmatter_split():
    text = "---\ntype: reference\nid: TEST\n---\n\nBody content here."
    fm, body = split_frontmatter(text)
    assert fm is not None
    assert "id: TEST" in fm
    assert "Body content here." in body


def test_frontmatter_no_frontmatter():
    text = "No frontmatter here.\nJust body text."
    fm, body = split_frontmatter(text)
    assert fm is None
    assert body == text


def test_frontmatter_mc_refs_array():
    fm_text = "type: reference\nid: TEST\nmc_refs:\n  - MC-REQ-184\n  - MC-KB-039\n"
    matches = extract_tokens_from_frontmatter(fm_text, Path("test.md"))
    found = sorted(m.token.value for m in matches)
    assert "MC-REQ-184" in found
    assert "MC-KB-039" in found


def test_frontmatter_atlas_refs_array():
    fm_text = (
        "type: reference\n"
        "atlas_refs:\n"
        "  - Atlas://People/Network/Rachel\n"
        "  - Atlas://Concepts/ACE Framework\n"
    )
    matches = extract_tokens_from_frontmatter(fm_text, Path("test.md"))
    atlas_paths = [m.token.value for m in matches if m.token.kind == "atlas-path"]
    assert "People/Network/Rachel" in atlas_paths
    assert "Concepts/ACE Framework" in atlas_paths


def test_frontmatter_wikilink_wrapped_alias():
    """parent_initiative carries '[[Full Title|MC-INIT-029]]' — extract alias."""
    fm_text = (
        'parent_initiative: "[[MC-INIT-029 - Mission Control Structural Split And Template Repo Extraction|MC-INIT-029]]"'
    )
    matches = extract_tokens_from_frontmatter(fm_text, Path("test.md"))
    ids = [m.token.value for m in matches if m.token.kind == "id"]
    assert "MC-INIT-029" in ids


def test_frontmatter_wikilink_no_alias():
    fm_text = 'design_note: "[[MC-KB-039]]"'
    matches = extract_tokens_from_frontmatter(fm_text, Path("test.md"))
    ids = [m.token.value for m in matches if m.token.kind == "id"]
    assert "MC-KB-039" in ids


def test_frontmatter_sky_mc_path_with_spaces():
    """Frontmatter strings can contain spaces in path tokens."""
    fm_text = 'mc_refs:\n  - "Sky-MC://01 Projects/Wednesday"\n'
    matches = extract_tokens_from_frontmatter(fm_text, Path("test.md"))
    sky_paths = [m.token.value for m in matches if m.token.kind == "sky-mc-path"]
    assert "01 Projects/Wednesday" in sky_paths


# ---------- end-to-end with fixture vault ----------


def test_vault_index_build_and_resolve(tmp_path: Path):
    """Build a fixture vault, scan, index, resolve."""
    vault = tmp_path / "fake-vault"
    mc_dir = vault / "00 Mission Control" / "Requests"
    mc_dir.mkdir(parents=True)

    target_note = mc_dir / "MC-REQ-001 - Target Note.md"
    target_note.write_text(
        "---\n"
        "type: request\n"
        "id: MC-REQ-001\n"
        'aliases: ["MC-REQ-001"]\n'
        "---\n\n"
        "Body of target note.\n"
    )

    source_note = mc_dir / "MC-REQ-002 - Source Note.md"
    source_note.write_text(
        "---\n"
        "type: request\n"
        "id: MC-REQ-002\n"
        "mc_refs:\n"
        "  - MC-REQ-001\n"
        "  - MC-REQ-999\n"
        "---\n\n"
        "Body mentions MC-REQ-001 again and `MC-REQ-888` in inline code.\n"
    )

    index = build_vault_index(vault, ["00 Mission Control"])
    assert "MC-REQ-001" in index
    assert index["MC-REQ-001"] == target_note

    matches = scan_note(source_note)
    raw_values = [m.token.value for m in matches]
    assert "MC-REQ-001" in raw_values
    assert "MC-REQ-999" in raw_values
    assert "MC-REQ-888" not in raw_values, "inline-code token should not be parsed"

    findings = [
        resolve_token_match(m, {"fake": vault}, {"fake": index}) for m in matches
    ]
    by_token = {f.token_raw: f for f in findings}
    assert by_token["MC-REQ-001"].severity == "cross-vault-resolved"
    assert by_token["MC-REQ-999"].severity == "cross-vault-stale"


# ---------- runner ----------


def _all_tests():
    return [name for name in globals() if name.startswith("test_")]


def main() -> int:
    failed = 0
    for name in _all_tests():
        fn = globals()[name]
        # Skip tests that need pytest fixtures (tmp_path)
        if "tmp_path" in fn.__code__.co_varnames:
            with tempfile.TemporaryDirectory() as td:
                try:
                    fn(Path(td))
                    print(f"PASS  {name}")
                except AssertionError as e:
                    failed += 1
                    print(f"FAIL  {name}: {e}")
                except Exception as e:
                    failed += 1
                    print(f"ERROR {name}: {type(e).__name__}: {e}")
        else:
            try:
                fn()
                print(f"PASS  {name}")
            except AssertionError as e:
                failed += 1
                print(f"FAIL  {name}: {e}")
            except Exception as e:
                failed += 1
                print(f"ERROR {name}: {type(e).__name__}: {e}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
