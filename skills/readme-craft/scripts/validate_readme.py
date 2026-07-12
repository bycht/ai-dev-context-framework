#!/usr/bin/env python3
"""Validate public README structure, links, privacy, and Mermaid hygiene."""

from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path
from urllib.parse import unquote


SKIP_DIRS = {
    ".git",
    ".venv",
    "venv",
    "node_modules",
    "vendor",
    "build",
    "dist",
    ".playwright-cli",
}

LANGUAGE_LABELS = (
    "English",
    "简体中文",
    "繁體中文",
    "Español",
    "Deutsch",
    "日本語",
    "Русский",
    "Português",
    "한국어",
)

PRIVATE_PATTERNS = {
    "Windows user path": re.compile(r"(?i)[A-Z]:[\\/]Users[\\/][^\\/\s<]+"),
    "macOS user path": re.compile(r"/Users/[^/\s<]+"),
    "Linux home path": re.compile(r"/home/[^/\s<]+"),
    "AppData path": re.compile(r"(?i)AppData[\\/]Local[\\/](?:Temp|Packages)"),
    "credential-like token": re.compile(
        r"(?i)(?:api[_-]?key|access[_-]?token|secret)[\s:=]+[A-Za-z0-9_\-]{16,}"
    ),
}

META_PATTERNS = (
    re.compile(r"(?i)aligned with .*readme"),
    re.compile(r"(?i)inspired by .*readme"),
    re.compile(r"参考.{0,30}README.{0,20}风格"),
    re.compile(r"对齐.{0,30}README"),
)

LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$", re.MULTILINE)
MERMAID_RE = re.compile(r"```mermaid\s*\n(.*?)\n```", re.DOTALL | re.IGNORECASE)
TABLE_DIVIDER_RE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(?:\|\s*:?-{3,}:?\s*)+\|?\s*$")


class Report:
    def __init__(self) -> None:
        self.errors: list[str] = []
        self.warnings: list[str] = []

    def error(self, path: Path, message: str) -> None:
        self.errors.append(f"{path}: {message}")

    def warn(self, path: Path, message: str) -> None:
        self.warnings.append(f"{path}: {message}")


def is_readme(path: Path) -> bool:
    return bool(re.fullmatch(r"README(?:[._-].+)?\.md", path.name, re.IGNORECASE))


def discover_readmes(root: Path) -> list[Path]:
    result: list[Path] = []
    for path in root.rglob("README*.md"):
        if not path.is_file() or not is_readme(path):
            continue
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        result.append(path)
    return sorted(result, key=lambda item: (len(item.relative_to(root).parts), str(item)))


def strip_markdown(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*_~]", "", text)
    return text.strip()


def github_slug(text: str) -> str:
    text = strip_markdown(text).lower()
    kept: list[str] = []
    for char in text:
        category = unicodedata.category(char)
        if char in {" ", "-", "_"} or category[0] in {"L", "N", "M"}:
            kept.append(char)
    return re.sub(r"[ _]+", "-", "".join(kept))


def anchors_for(path: Path, cache: dict[Path, set[str]]) -> set[str]:
    path = path.resolve()
    if path in cache:
        return cache[path]
    text = path.read_text(encoding="utf-8")
    anchors = set(re.findall(r"<a\s+(?:name|id)=[\"']([^\"']+)[\"']", text, re.I))
    counts: Counter[str] = Counter()
    for _, heading in HEADING_RE.findall(text):
        base = github_slug(heading)
        if not base:
            continue
        index = counts[base]
        anchors.add(base if index == 0 else f"{base}-{index}")
        counts[base] += 1
    cache[path] = anchors
    return anchors


def split_link(raw: str) -> tuple[str, str]:
    target = raw.strip()
    if target.startswith("<") and target.endswith(">"):
        target = target[1:-1]
    if " " in target and not target.startswith("#"):
        target = target.split(" ", 1)[0]
    target = unquote(target)
    path_part, _, fragment = target.partition("#")
    path_part = path_part.split("?", 1)[0]
    return path_part, fragment


def check_links(path: Path, text: str, report: Report, anchor_cache: dict[Path, set[str]]) -> None:
    for raw in LINK_RE.findall(text):
        if re.match(r"(?i)^(?:https?|mailto|tel|data|javascript):", raw.strip()):
            continue
        path_part, fragment = split_link(raw)
        destination = path if not path_part else (path.parent / path_part).resolve()
        if destination.is_dir():
            readme_candidate = destination / "README.md"
            if fragment and readme_candidate.exists():
                destination = readme_candidate
            else:
                continue
        if path_part and not destination.exists():
            report.error(path, f"missing local link target: {raw}")
            continue
        if fragment and destination.exists() and destination.suffix.lower() == ".md":
            if fragment not in anchors_for(destination, anchor_cache):
                report.error(path, f"missing Markdown anchor: {raw}")


def check_tables(path: Path, text: str, report: Report) -> None:
    for line_number, line in enumerate(text.splitlines(), 1):
        if not TABLE_DIVIDER_RE.match(line):
            continue
        columns = len([cell for cell in line.strip().strip("|").split("|") if cell.strip()])
        if columns > 4:
            report.warn(path, f"line {line_number}: table has {columns} columns")


def check_mermaid(path: Path, text: str, report: Report) -> None:
    for index, block in enumerate(MERMAID_RE.findall(text), 1):
        style_lines = [
            line.strip()
            for line in block.splitlines()
            if line.strip().startswith(("style ", "classDef "))
        ]
        if "flowchart" in block and not style_lines:
            report.warn(path, f"Mermaid block {index}: flowchart has no explicit color styles")
        for line in style_lines:
            if "color:#000" not in line.replace(" ", ""):
                report.error(path, f"Mermaid block {index}: style lacks color:#000: {line}")

        incoming: Counter[str] = Counter()
        for line in block.splitlines():
            match = re.search(r"(?:-->|-\.->|\.->)\s*([A-Za-z][A-Za-z0-9_]*)\s*(?:[\[(]|$)", line)
            if match:
                incoming[match.group(1)] += 1
        if incoming and max(incoming.values()) > 4:
            node, count = incoming.most_common(1)[0]
            report.warn(
                path,
                f"Mermaid block {index}: node {node} has {count} incoming branches; render for excessive height",
            )


def language_labels(text: str) -> set[str]:
    return {label for label in LANGUAGE_LABELS if f"**{label}**" in text}


def language_for_path(path: Path, root: Path) -> str | None:
    relative = path.relative_to(root)
    if path.name.casefold() == "readme.md" and "lang" not in {part.casefold() for part in relative.parts}:
        return "English"
    key = path.stem.upper().replace("-", "_").replace(".", "_")
    if any(token in key for token in ("ZH_TW", "ZH_HK", "ZH_HANT", "TW", "HANT")):
        return "繁體中文"
    if any(token in key for token in ("ZH_CN", "ZH_HANS", "ZH", "CN", "HANS")):
        return "简体中文"
    for token, label in (
        ("ES", "Español"),
        ("DE", "Deutsch"),
        ("JA", "日本語"),
        ("JP", "日本語"),
        ("RU", "Русский"),
        ("PT", "Português"),
        ("KO", "한국어"),
        ("KR", "한국어"),
    ):
        if re.search(rf"(?:^|_){token}(?:_|$)", key):
            return label
    return None


def check_language_navigation(
    root: Path,
    full_pages: list[tuple[Path, str]],
    report: Report,
) -> None:
    expected = {
        label
        for path, _ in full_pages
        if (label := language_for_path(root / path, root)) is not None
    }
    if len(expected) < 2:
        return

    expected_order = [label for label in LANGUAGE_LABELS if label in expected]
    for relative, text in full_pages:
        current = language_labels(text)
        if current != expected:
            missing = ", ".join(label for label in expected_order if label not in current) or "none"
            extra = ", ".join(label for label in LANGUAGE_LABELS if label in current - expected) or "none"
            report.error(relative, f"language navigation differs from discovered language files; missing={missing}; extra={extra}")
            continue

        positions = [text.find(f"**{label}**") for label in expected_order]
        if positions != sorted(positions):
            report.error(relative, "language navigation order is inconsistent")

        current_label = language_for_path(root / relative, root)
        if current_label:
            match = re.search(
                rf"\[\*\*{re.escape(current_label)}\*\*\]\(([^)]+)\)",
                text,
            )
            if not match:
                report.error(relative, f"language navigation lacks a self-link for {current_label}")
            else:
                path_part, _ = split_link(match.group(1))
                destination = (root / relative).parent / path_part
                if destination.resolve() != (root / relative).resolve():
                    report.error(relative, f"language self-link for {current_label} points elsewhere")


def check_full_page(path: Path, text: str, report: Report) -> None:
    if '<div align="center">' not in text:
        report.error(path, "full README lacks a centered hero")
    if not re.search(r"^#\s+\S", text, re.MULTILINE):
        report.error(path, "full README lacks an H1 title")

    badge_count = len(re.findall(r"img\.shields\.io", text, re.I))
    if badge_count < 8:
        report.warn(path, f"only {badge_count} shields.io badges; target two balanced rows of 8–9")
    if badge_count and not re.search(r"(?i)(?:EF4444|DC2626|E11D48|critical|important|red)", text):
        report.warn(path, "badge set has no meaningful red badge")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", nargs="?", default=".", help="repository root")
    parser.add_argument(
        "--deny-token",
        action="append",
        default=[],
        help="case-insensitive private token or old name that must not appear",
    )
    args = parser.parse_args()

    root = Path(args.root).expanduser().resolve()
    report = Report()
    if not root.is_dir():
        print(f"ERROR: repository root does not exist: {root}", file=sys.stderr)
        return 2

    readmes = discover_readmes(root)
    if not readmes:
        print(f"ERROR: no README files found under {root}", file=sys.stderr)
        return 2

    anchor_cache: dict[Path, set[str]] = {}
    full_pages: list[tuple[Path, str]] = []
    for path in readmes:
        relative = path.relative_to(root)
        text = path.read_text(encoding="utf-8")

        if "{{" in text or "}}" in text:
            report.error(relative, "unresolved template placeholder")

        for label, pattern in PRIVATE_PATTERNS.items():
            if pattern.search(text):
                report.error(relative, f"possible private content: {label}")
        for token in args.deny_token:
            if token.casefold() in text.casefold():
                report.error(relative, f"denied token found: {token}")
        for pattern in META_PATTERNS:
            if pattern.search(text):
                report.warn(relative, "README contains presentation-process meta commentary")
        if re.search(r"^#{1,6}\s+(?:🆕|⚠️?)", text, re.MULTILINE):
            report.warn(relative, "heading uses an icon with inconsistent GitHub rendering")

        check_links(path, text, report, anchor_cache)
        check_tables(relative, text, report)
        check_mermaid(relative, text, report)

        is_full = (
            relative == Path("README.md")
            or "docs/lang" in relative.as_posix()
            or (relative.parent == Path(".") and language_for_path(path, root) is not None)
        )
        if is_full and len(text.splitlines()) > 20:
            check_full_page(relative, text, report)
            full_pages.append((relative, text))

    check_language_navigation(root, full_pages, report)

    for message in report.warnings:
        print(f"WARN: {message}")
    for message in report.errors:
        print(f"ERROR: {message}")

    print(
        f"Checked {len(readmes)} README file(s): "
        f"{len(report.errors)} error(s), {len(report.warnings)} warning(s)"
    )
    return 1 if report.errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
