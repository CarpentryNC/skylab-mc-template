#!/usr/bin/env python3
"""
vault-cross-link-resolver

Resolves cross-vault canonical-ID tokens between Sky-MC and Daily Driver vaults.

Token grammar (per SKILL.md):
  - MC-(INIT|REQ|KB|REVIEW|AGENT|OWNER|ASSIGNEE)-NNN  (Sky-MC IDs)
  - Sky-MC://<path>                                    (Sky-MC literal paths)
  - Atlas://<path>                                     (Daily Driver Atlas)
  - Calendar://YYYY-MM-DD                              (Daily Driver daily note)
  - Calendar://<path>                                  (Daily Driver Calendar literal)

Spec: ./SKILL.md
Bootstrap manifest: ./vaults.yaml

Usage:
    uv run resolver.py
    uv run resolver.py --output-format jsonl --output findings.jsonl
    uv run resolver.py --scope sky-mc --verbose
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Optional

try:
    import yaml
except ImportError:
    sys.stderr.write("error: pyyaml not installed. Run `uv sync` in this directory.\n")
    sys.exit(2)


# ---------- token grammar (body extraction) ----------

ID_TOKEN_RE = re.compile(
    r"\bMC-(?P<kind>INIT|REQ|KB|REVIEW|AGENT|OWNER|ASSIGNEE)-(?P<num>\d+)\b"
)
SKY_MC_PATH_RE = re.compile(r"Sky-MC://([^\s\)\]\|`<>]+)")
ATLAS_PATH_RE = re.compile(r"Atlas://([^\s\)\]\|`<>]+)")
CALENDAR_DATE_RE = re.compile(r"Calendar://(\d{4}-\d{2}-\d{2})\b")
CALENDAR_PATH_RE = re.compile(r"Calendar://([^\s\)\]\|`<>0-9][^\s\)\]\|`<>]*)")

BODY_TOKEN_PATTERNS = [
    ("id", ID_TOKEN_RE),
    ("sky-mc-path", SKY_MC_PATH_RE),
    ("atlas-path", ATLAS_PATH_RE),
    ("calendar-date", CALENDAR_DATE_RE),
    ("calendar-path", CALENDAR_PATH_RE),
]

# Frontmatter values are structured YAML — allow whitespace inside paths.
FM_SCHEME_PREFIXES = [
    ("Sky-MC://", "sky-mc-path"),
    ("Atlas://", "atlas-path"),
    ("Calendar://", "calendar-path-or-date"),
]

REF_FIELDS = (
    "mc_refs",
    "atlas_refs",
    "parent_initiatives",
    "parent_requests",
    "child_requests",
    "child_initiatives",
)


# ---------- data classes ----------


@dataclass(frozen=True)
class Token:
    raw: str       # original string as found
    kind: str      # 'id' | 'sky-mc-path' | 'atlas-path' | 'calendar-date' | 'calendar-path'
    value: str     # normalized lookup value


@dataclass(frozen=True)
class TokenMatch:
    token: Token
    source: Path
    line: int
    col: int
    context: str   # 'body' | 'frontmatter:<field>'


@dataclass
class Finding:
    token_raw: str
    token_kind: str
    source_note: str
    source_line: int
    source_context: str
    severity: str  # 'cross-vault-resolved' | 'cross-vault-stale' | 'cross-vault-ambiguous' | 'cross-vault-archived'
    resolved_in: Optional[str] = None
    resolved_path: Optional[str] = None
    notes: Optional[str] = None
    checked_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


# ---------- markdown parsing ----------

CODE_FENCE_RE = re.compile(r"^(\s*)(`{3,}|~{3,})")


def strip_inline_code(line: str) -> str:
    """Replace inline `code` content with spaces (preserves column positions)."""
    result = []
    in_code = False
    for ch in line:
        if ch == "`":
            in_code = not in_code
            result.append(" ")
        elif in_code:
            result.append(" ")
        else:
            result.append(ch)
    return "".join(result)


def split_frontmatter(text: str) -> tuple[Optional[str], str]:
    """Split YAML frontmatter from body. Returns (frontmatter_text, body_text)."""
    if not text.startswith("---\n"):
        return None, text
    end = text.find("\n---\n", 4)
    if end < 0:
        return None, text
    return text[4:end], text[end + 5 :]


def extract_tokens_from_text(
    text: str,
    source: Path,
    line_offset: int = 0,
    context: str = "body",
) -> list[TokenMatch]:
    """Markdown-context-aware token extraction. Skips code fences and inline backticks."""
    matches: list[TokenMatch] = []
    in_fence = False
    fence_char = None

    for i, line in enumerate(text.split("\n")):
        line_num = i + 1 + line_offset

        fence_match = CODE_FENCE_RE.match(line)
        if fence_match:
            marker = fence_match.group(2)
            if not in_fence:
                in_fence = True
                fence_char = marker[0]
            elif marker[0] == fence_char:
                in_fence = False
                fence_char = None
            continue

        if in_fence:
            continue

        cleaned = strip_inline_code(line)

        for kind, pattern in BODY_TOKEN_PATTERNS:
            for m in pattern.finditer(cleaned):
                raw = m.group(0)
                value = raw if kind == "id" else m.group(1)
                matches.append(
                    TokenMatch(
                        token=Token(raw=raw, kind=kind, value=value),
                        source=source,
                        line=line_num,
                        col=m.start(),
                        context=context,
                    )
                )

    return matches


def parse_single_string_as_token(
    s: str,
    source: Path,
    context: str,
) -> list[TokenMatch]:
    """Parse a single frontmatter string. Returns list (may match multiple tokens within one string)."""
    s = s.strip()
    if not s:
        return []

    # Strip wikilink wrapper: "[[MC-INIT-029 - Long Title|MC-INIT-029]]" → "MC-INIT-029"
    inner = s
    if inner.startswith("[[") and inner.endswith("]]"):
        inner = inner[2:-2]
        if "|" in inner:
            inner = inner.split("|")[-1]
        # Strip table-cell pipe escapes within wikilink
        inner = inner.replace("\\|", "|").strip()

    # Full-match as a single ID
    m = ID_TOKEN_RE.fullmatch(inner)
    if m:
        return [
            TokenMatch(
                token=Token(raw=s, kind="id", value=m.group(0)),
                source=source,
                line=0,
                col=0,
                context=context,
            )
        ]

    # Full-match as a scheme path (Sky-MC://, Atlas://, Calendar://)
    for prefix, kind in FM_SCHEME_PREFIXES:
        if inner.startswith(prefix):
            value = inner[len(prefix) :]
            if kind == "calendar-path-or-date":
                if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
                    kind = "calendar-date"
                else:
                    kind = "calendar-path"
            return [
                TokenMatch(
                    token=Token(raw=s, kind=kind, value=value),
                    source=source,
                    line=0,
                    col=0,
                    context=context,
                )
            ]

    # Wikilink with embedded ID (the wrapper case where alias resolution failed)
    matches: list[TokenMatch] = []
    for kind, pattern in BODY_TOKEN_PATTERNS:
        for m in pattern.finditer(inner):
            raw = m.group(0)
            value = raw if kind == "id" else m.group(1)
            matches.append(
                TokenMatch(
                    token=Token(raw=raw, kind=kind, value=value),
                    source=source,
                    line=0,
                    col=m.start(),
                    context=context,
                )
            )
    return matches


def extract_tokens_from_frontmatter(fm_text: str, source: Path) -> list[TokenMatch]:
    """Extract tokens from known reference fields in YAML frontmatter."""
    if not fm_text:
        return []
    try:
        fm = yaml.safe_load(fm_text) or {}
    except yaml.YAMLError:
        return []

    matches: list[TokenMatch] = []
    for field_name in REF_FIELDS:
        items = fm.get(field_name)
        if items is None:
            continue
        if isinstance(items, str):
            items = [items]
        if not isinstance(items, list):
            continue
        for item in items:
            if not isinstance(item, str):
                continue
            matches.extend(
                parse_single_string_as_token(
                    item, source, context=f"frontmatter:{field_name}"
                )
            )

    # Also scan singular reference fields
    for field_name in ("initiative_note", "parent_initiative", "parent_request",
                       "design_note", "output_note", "superseded_by",
                       "parent_mc_initiative"):
        value = fm.get(field_name)
        if isinstance(value, str):
            matches.extend(
                parse_single_string_as_token(
                    value, source, context=f"frontmatter:{field_name}"
                )
            )

    return matches


def scan_note(path: Path) -> list[TokenMatch]:
    """Scan one note for all canonical-ID tokens."""
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return []

    fm_text, body = split_frontmatter(text)
    matches = []
    if fm_text:
        matches.extend(extract_tokens_from_frontmatter(fm_text, path))
        body_line_offset = fm_text.count("\n") + 2  # +2 for --- delimiters
    else:
        body_line_offset = 0
    matches.extend(
        extract_tokens_from_text(body, path, line_offset=body_line_offset, context="body")
    )
    return matches


# ---------- vault indexing ----------


_ID_LINE_RE = re.compile(r"^id:\s*(.+?)\s*$", re.MULTILINE)
_ALIAS_LINE_RE = re.compile(r"^\s*-\s*(.+?)\s*$")


def _fallback_frontmatter_parse(fm_text: str) -> dict:
    """Salvage `id:` and `aliases:` when YAML parsing fails (handles malformed
    multi-line strings, embedded quotes, etc., that block strict YAML)."""
    result: dict = {}
    m = _ID_LINE_RE.search(fm_text)
    if m:
        val = m.group(1).strip().strip('"').strip("'")
        if val:
            result["id"] = val
    # Aliases block: lines that follow `aliases:` until the next top-level key.
    in_aliases = False
    aliases: list[str] = []
    for line in fm_text.split("\n"):
        stripped = line.lstrip()
        if line.startswith("aliases:"):
            in_aliases = True
            continue
        if in_aliases:
            am = _ALIAS_LINE_RE.match(line)
            if am:
                v = am.group(1).strip().strip('"').strip("'")
                if v:
                    aliases.append(v)
                continue
            if line and not line[0].isspace():
                in_aliases = False
    if aliases:
        result["aliases"] = aliases
    return result


def read_frontmatter_dict(path: Path) -> dict:
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return {}
    fm_text, _ = split_frontmatter(text)
    if not fm_text:
        return {}
    try:
        result = yaml.safe_load(fm_text)
        if isinstance(result, dict):
            return result
    except yaml.YAMLError:
        pass
    # Strict YAML failed — fall back to regex extraction of known fields.
    return _fallback_frontmatter_parse(fm_text)


def build_vault_index(vault_root: Path, scopes: list[str]) -> dict[str, Path]:
    """Build (id-or-alias → file path) map for a vault's scopes."""
    index: dict[str, Path] = {}
    for scope in scopes:
        scope_path = vault_root / scope
        if not scope_path.exists():
            continue
        for md_path in scope_path.rglob("*.md"):
            fm = read_frontmatter_dict(md_path)
            note_id = fm.get("id")
            if isinstance(note_id, str):
                index[note_id] = md_path
            aliases = fm.get("aliases")
            if isinstance(aliases, list):
                for alias in aliases:
                    if isinstance(alias, str):
                        index.setdefault(alias, md_path)
    return index


# ---------- resolution ----------


def resolve_id_token(
    tm: TokenMatch,
    vault_indexes: dict[str, dict[str, Path]],
) -> Finding:
    token = tm.token
    hits = [(vk, idx[token.value]) for vk, idx in vault_indexes.items() if token.value in idx]
    if not hits:
        return Finding(
            token_raw=token.raw,
            token_kind=token.kind,
            source_note=str(tm.source),
            source_line=tm.line,
            source_context=tm.context,
            severity="cross-vault-stale",
            notes="No note carries this id: or aliases:",
        )
    if len(hits) > 1:
        return Finding(
            token_raw=token.raw,
            token_kind=token.kind,
            source_note=str(tm.source),
            source_line=tm.line,
            source_context=tm.context,
            severity="cross-vault-ambiguous",
            notes="Found in multiple vaults: " + ", ".join(f"{vk}:{p}" for vk, p in hits),
        )
    vk, target_path = hits[0]
    severity = (
        "cross-vault-archived" if "90 Archive" in str(target_path) else "cross-vault-resolved"
    )
    return Finding(
        token_raw=token.raw,
        token_kind=token.kind,
        source_note=str(tm.source),
        source_line=tm.line,
        source_context=tm.context,
        severity=severity,
        resolved_in=vk,
        resolved_path=str(target_path),
    )


def resolve_path_token(
    tm: TokenMatch,
    vault_roots: dict[str, Path],
) -> Finding:
    token = tm.token
    target_vault, prefix = {
        "sky-mc-path": ("sky-mc", ""),
        "atlas-path": ("daily-driver", "Atlas/"),
        "calendar-path": ("daily-driver", "Calendar/"),
        "calendar-date": ("daily-driver", "Calendar/Daily Notes/"),
    }[token.kind]

    if target_vault not in vault_roots:
        return Finding(
            token_raw=token.raw,
            token_kind=token.kind,
            source_note=str(tm.source),
            source_line=tm.line,
            source_context=tm.context,
            severity="cross-vault-stale",
            notes=f'Target vault "{target_vault}" not configured.',
        )

    root = vault_roots[target_vault]
    if token.kind == "calendar-date":
        value = token.value + ".md"
    else:
        value = token.value

    candidates = [root / prefix / value]
    if not value.endswith(".md"):
        candidates.append(root / prefix / (value + ".md"))
    # Also try as a folder (resolve to its README.md or _index.md)
    candidates.append(root / prefix / value / "README.md")
    candidates.append(root / prefix / value / "_index.md")

    for cand in candidates:
        if cand.exists():
            severity = (
                "cross-vault-archived"
                if "90 Archive" in str(cand)
                else "cross-vault-resolved"
            )
            return Finding(
                token_raw=token.raw,
                token_kind=token.kind,
                source_note=str(tm.source),
                source_line=tm.line,
                source_context=tm.context,
                severity=severity,
                resolved_in=target_vault,
                resolved_path=str(cand),
            )

    return Finding(
        token_raw=token.raw,
        token_kind=token.kind,
        source_note=str(tm.source),
        source_line=tm.line,
        source_context=tm.context,
        severity="cross-vault-stale",
        notes=f"Path not found in {target_vault}.",
    )


def resolve_token_match(
    tm: TokenMatch,
    vault_roots: dict[str, Path],
    vault_indexes: dict[str, dict[str, Path]],
) -> Finding:
    if tm.token.kind == "id":
        return resolve_id_token(tm, vault_indexes)
    return resolve_path_token(tm, vault_roots)


# ---------- output ----------


SEVERITY_ORDER = [
    "cross-vault-stale",
    "cross-vault-ambiguous",
    "cross-vault-archived",
    "cross-vault-resolved",
]


def emit_markdown(findings: list[Finding], stream) -> None:
    by_severity: dict[str, list[Finding]] = {}
    for f in findings:
        by_severity.setdefault(f.severity, []).append(f)

    stream.write("# vault-cross-link-resolver report\n\n")
    stream.write(f"Generated: {datetime.now(timezone.utc).isoformat()}\n\n")
    stream.write(f"Total findings: {len(findings)}\n\n")

    if not findings:
        stream.write("_No findings._\n")
        return

    for sev in SEVERITY_ORDER:
        items = by_severity.get(sev, [])
        if not items:
            continue
        stream.write(f"## {sev} ({len(items)})\n\n")
        # Group by source note for readability
        by_source: dict[str, list[Finding]] = {}
        for f in items:
            by_source.setdefault(f.source_note, []).append(f)
        for src in sorted(by_source):
            stream.write(f"### `{src}`\n\n")
            for f in by_source[src]:
                line_str = f":{f.source_line}" if f.source_line else ""
                base = f"- `{f.token_raw}`{line_str} ({f.source_context})"
                if f.resolved_in:
                    base += f" → {f.resolved_in}: `{f.resolved_path}`"
                if f.notes:
                    base += f" — {f.notes}"
                stream.write(base + "\n")
            stream.write("\n")


def emit_jsonl(findings: list[Finding], stream) -> None:
    for f in findings:
        stream.write(json.dumps(asdict(f)) + "\n")


# ---------- main ----------


def expand_path(p: str) -> Path:
    return Path(os.path.expanduser(p)).resolve()


def load_manifest(manifest_path: Path) -> dict:
    with manifest_path.open() as f:
        return yaml.safe_load(f) or {}


def main(argv: Optional[list[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Cross-vault canonical-token resolver (per Sky-MC vault-cross-link-resolver SKILL.md)."
    )
    parser.add_argument(
        "--manifest",
        default=None,
        help="Path to vaults.yaml (default: alongside this script).",
    )
    parser.add_argument(
        "--scope",
        choices=["all", "sky-mc", "daily-driver"],
        default="all",
        help="Limit scan to one vault.",
    )
    parser.add_argument(
        "--mode",
        choices=["report-only"],
        default="report-only",
        help="Currently only report-only is supported.",
    )
    parser.add_argument(
        "--output-format",
        choices=["markdown", "jsonl"],
        default="markdown",
    )
    parser.add_argument(
        "--output",
        default=None,
        help="Write to file instead of stdout.",
    )
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Include cross-vault-resolved findings in the report.",
    )
    args = parser.parse_args(argv)

    manifest_path = (
        Path(args.manifest)
        if args.manifest
        else Path(__file__).resolve().parent / "vaults.yaml"
    )
    manifest = load_manifest(manifest_path)
    vaults_config = manifest.get("vaults", {})

    vault_roots = {k: expand_path(v["root"]) for k, v in vaults_config.items()}
    vault_scopes = {k: v.get("scopes", []) for k, v in vaults_config.items()}

    # Build vault indexes for all configured vaults — IDs may resolve across vaults
    vault_indexes: dict[str, dict[str, Path]] = {}
    for vk in vault_roots:
        vault_indexes[vk] = build_vault_index(vault_roots[vk], vault_scopes[vk])

    # Scan source notes only from selected vaults (per --scope)
    all_matches: list[TokenMatch] = []
    for vk in vault_roots:
        if args.scope != "all" and args.scope != vk:
            continue
        for scope in vault_scopes[vk]:
            scope_path = vault_roots[vk] / scope
            if not scope_path.exists():
                continue
            for md_path in scope_path.rglob("*.md"):
                all_matches.extend(scan_note(md_path))

    findings = [resolve_token_match(tm, vault_roots, vault_indexes) for tm in all_matches]

    if not args.verbose:
        findings = [f for f in findings if f.severity != "cross-vault-resolved"]

    out_stream = open(args.output, "w") if args.output else sys.stdout
    try:
        if args.output_format == "jsonl":
            emit_jsonl(findings, out_stream)
        else:
            emit_markdown(findings, out_stream)
    finally:
        if args.output:
            out_stream.close()

    # Exit code: non-zero if any unresolved findings (suitable for CI gates)
    has_issues = any(
        f.severity in ("cross-vault-stale", "cross-vault-ambiguous") for f in findings
    )
    return 1 if has_issues else 0


if __name__ == "__main__":
    sys.exit(main())
