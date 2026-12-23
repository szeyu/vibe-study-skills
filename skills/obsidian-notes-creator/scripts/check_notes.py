#!/usr/bin/env python3
"""Check Obsidian study notes in a folder. Standard library only.

Errors (exit code 1):
  - wikilinks, Markdown links, and embeds whose file, heading, or block is missing
  - unclosed frontmatter or code fences; tag/alias/cssclass properties, and
    tags/aliases/cssclasses that are not lists (Obsidian 1.9+ ignores both)
  - folded question/answer callouts
  - Mermaid reserved words used as names, and blocks that fail to render in `mmdc`
Warnings (exit code 0):
  - no frontmatter, links that match several notes, long paragraphs

Not checked: mathematics, facts, SVG appearance, external URLs, plugin syntax.

Usage:
    python3 check_notes.py <folder or note> [--no-mermaid] [--max-sentences 3]
Env:
    MMDC_PUPPETEER_CONFIG  optional puppeteer config file passed to mmdc (-p)
"""
import argparse
import collections
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from urllib.parse import unquote

RENDER_WORKERS = 4  # each mmdc starts a browser, so keep this small
RENDER_TIMEOUT = 60

FENCE_OPEN = re.compile(r"^((?:[ \t]*>)*[ \t]*(?:[-*+][ \t]+|\d+[.)][ \t]+)?)(`{3,}|~{3,})(.*)$")
INLINE_CODE = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)")
COMMENT = re.compile(r"%%.*?%%|<!--.*?-->", re.S)
BLOCK_MATH = re.compile(r"\$\$.*?\$\$", re.S)
# The first branch keeps wikilinks whole: a linked heading may contain maths.
INLINE_MATH = re.compile(r"(\[\[[^\[\]\n]+\]\])|(?<![\\$])\$(?![\s$])[^$\n]*?(?<![\s\\])\$(?!\d)")
WIKILINK = re.compile(r"\[\[([^\[\]\n]+)\]\]")
MDLINK = re.compile(r"(?<!\\)\]\((?:<([^>\n]+)>|((?:[^()\s]|\([^()\s]*\))+))(?:\s+[\"'][^\n]*?[\"'])?\)")
SCHEME = re.compile(r"^[a-z][a-z0-9+.-]*:", re.I)
HEADING = re.compile(r"^[ \t]*(?:>[ \t]*)*#{1,6}[ \t]+(.+?)[ \t]*#*[ \t]*$", re.M)
BLOCK_ID = re.compile(r"(?:^|\s|\]\])\^([A-Za-z0-9-]+)[ \t]*$", re.M)
FOLDED = re.compile(r"\[!(?:question|help|faq|success|check|done|answer|solution)(?:\|[^\]]*)?\][+-]", re.I)
ABBREVIATION = re.compile(r"\b(?:e\.g|i\.e|etc|vs|cf|al|approx|Fig|Eq|Sec|Ch|No|Dr|Mr|Ms|Prof|St)\.")
SENTENCE_END = re.compile(r"[.!?][\"'”’)*_]*(?=\s|$)")
NOT_PROSE = re.compile(r"\s*(?:[-*+]\s|\d+[.)]\s|[|>#<$]|!\[|\[\^|\^)")
SEQUENCE_NAME = re.compile(
    r"^\s*(?:create\s+)?(?:participant|actor)\s+(end|opt|alt|loop|par|off)\b", re.I | re.M)
FLOW_END = re.compile(r"(?:[>|&]|--|==)[ \t]*end[ \t]*(?:$|[\[({;&-])|^[ \t]*end[ \t]*(?:[\[({]|--|==)", re.M)

Block = collections.namedtuple("Block", "line language code")


def blank(match):
    """Remove matched text but keep its line breaks, so line numbers stay right."""
    return "\n" * match.group(0).count("\n") or " "


def split_fences(text):
    """Return (text with fenced blocks blanked, blocks, line of an unclosed fence)."""
    prose, blocks = [], []
    fence = None
    for number, line in enumerate(text.split("\n"), 1):
        if fence:
            depth, marker, block_line, language, code = fence
            inner = re.sub(r"^(?:[ \t]*>[ \t]?){%d}" % depth, "", line) if depth else line
            left_callout = depth and not line.lstrip().startswith(">")
            closing = re.match(r"[ \t]*(`{3,}|~{3,})[ \t]*$", inner)
            closed = closing and closing[1][0] == marker[0] and len(closing[1]) >= len(marker)
            if closed or left_callout:
                blocks.append(Block(block_line, language, "\n".join(code) + "\n"))
                fence = None
            else:
                code.append(inner)
            if not left_callout:
                prose.append("")
                continue
        opening = FENCE_OPEN.match(line)
        if opening and not (opening[2][0] == "`" and "`" in opening[3]):
            info = opening[3].split()
            fence = (opening[1].count(">"), opening[2], number, info[0].lower() if info else "", [])
            prose.append("")
        else:
            prose.append(line)
    return "\n".join(prose), blocks, fence[2] if fence else None


def plain(heading):
    """Reduce a heading to its letters and digits, the way links loosely match it."""
    heading = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", heading)
    heading = re.sub(r"\]\([^)]*\)", "", unquote(heading))
    return re.sub(r"[\W_]+", "", heading).casefold()


class Vault:
    """Every visible file in the vault, resolved the way Obsidian resolves links."""

    def __init__(self, start):
        self.root = self.find_root(start)
        self.by_name = collections.defaultdict(list)
        self.anchor_cache = {}
        for folder, folders, files in os.walk(self.root):
            folders[:] = [f for f in folders if not f.startswith(".") and f != "node_modules"]
            for name in files:
                self.by_name[name.casefold()].append(Path(folder, name))

    @staticmethod
    def find_root(start):
        parents = [start, *start.parents]
        for marker in (".obsidian", ".git"):
            for folder in parents:
                if (folder / marker).exists():
                    return folder
        return start

    def resolve(self, target, note):
        """Return the matching files: none is broken, several is ambiguous."""
        for wanted in (target + ".md", target):
            if wanted.startswith(("./", "../")):
                exact = [Path(os.path.normpath(note.parent / wanted))]
            else:
                exact = [self.root / wanted.lstrip("/"), note.parent / wanted]
            named = self.by_name.get(Path(wanted).name.casefold(), [])
            for path in exact:
                same = [p for p in named if str(p).casefold() == str(path).casefold()]
                if same:
                    return same[:1]
            if not wanted.startswith(("./", "../")):
                suffix = "/" + wanted.lstrip("/").casefold()
                found = [p for p in named if p.as_posix().casefold().endswith(suffix)]
                if found:
                    return found
        return []

    def has_anchor(self, path, anchor):
        if path not in self.anchor_cache:
            prose, _, _ = split_fences(path.read_text(encoding="utf-8", errors="replace"))
            self.anchor_cache[path] = (
                {plain(h) for h in HEADING.findall(prose)},
                {b.casefold() for b in BLOCK_ID.findall(prose)},
            )
        headings, block_ids = self.anchor_cache[path]
        if anchor.startswith("^"):
            return anchor[1:].casefold() in block_ids
        return all(plain(part) in headings for part in anchor.split("#") if part)


class Report:
    def __init__(self):
        self.errors, self.warnings = [], []

    def error(self, where, line, message):
        self.errors.append((str(where), line, message))

    def warn(self, where, line, message):
        self.warnings.append((str(where), line, message))


def check_frontmatter(rel, text, report):
    """Check the properties block and return the line where the body starts."""
    lines = text.split("\n")
    if lines[0].rstrip() != "---":
        report.warn(rel, 1, "no frontmatter")
        return 1
    end = next((i for i, ln in enumerate(lines[1:], 1) if ln.rstrip() == "---"), None)
    if end is None:
        report.error(rel, 1, "frontmatter has no closing ---")
        return 1
    for i in range(1, end):
        prop = re.match(r"(tags?|alias(?:es)?|cssclass(?:es)?)[ \t]*:(.*)$", lines[i])
        if not prop:
            continue
        name, value = prop[1], re.sub(r"(?:^|\s)#.*$", "", prop[2]).strip()
        if name in ("tag", "alias", "cssclass"):
            report.error(rel, i + 1, f"'{name}' is ignored since Obsidian 1.9: use the plural, as a list")
        elif value and not value.startswith("["):
            report.error(rel, i + 1, f"'{name}' must be a list, not text")
    return end + 2


def check_links(rel, note, prose, vault, report):
    found = []
    for match in WIKILINK.finditer(prose):
        target = re.split(r"\\?\|", match[1], maxsplit=1)[0]
        found.append((match.start(), f"[[{match[1]}]]", target))
    for match in MDLINK.finditer(prose):
        target = match[1] or match[2]
        if not SCHEME.match(target) and not target.startswith("//"):
            found.append((match.start(), f"({target})", unquote(target)))
    for start, shown, target in sorted(found):
        line = prose.count("\n", 0, start) + 1
        name, _, anchor = target.strip().partition("#")
        files = vault.resolve(name.strip(), note) if name.strip() else [note]
        if not files:
            report.error(rel, line, f"broken link {shown}")
        elif len(files) > 1:
            places = ", ".join(str(p.relative_to(vault.root)) for p in files[:3])
            report.warn(rel, line, f"ambiguous link {shown}: add a folder ({places})")
        elif anchor and files[0].suffix.lower() == ".md" and not vault.has_anchor(files[0], anchor):
            report.error(rel, line, f"missing heading or block {shown}")


def check_paragraphs(rel, prose, first_line, limit, report):
    paragraph, start = [], 0
    for number, line in enumerate(prose.split("\n") + [""], 1):
        if number < first_line:
            continue
        if line.strip() and not NOT_PROSE.match(line):
            start = start or number
            paragraph.append(line.strip())
            continue
        if paragraph:
            text = " ".join(paragraph)
            count = len(SENTENCE_END.findall(ABBREVIATION.sub("abbr", text)))
            if count > limit:
                report.warn(rel, start, f"paragraph has {count} sentences: {text[:60]!r}")
        paragraph, start = [], 0


def check_mermaid_names(rel, block, report):
    kind = re.search(r"^\s*(sequenceDiagram|flowchart|graph)\b", block.code, re.M)
    if not kind:
        return
    if kind[1] == "sequenceDiagram":
        names = SEQUENCE_NAME.findall(block.code)
    else:
        names = ["end"] if FLOW_END.search(block.code) else []
    for name in names:
        report.error(rel, block.line, f"mermaid uses the reserved word {name!r} as a name")


def check_note(note, rel, vault, limit, report):
    """Check one note and return its Mermaid blocks."""
    text = note.read_text(encoding="utf-8-sig", errors="replace")
    first_line = check_frontmatter(rel, text, report)
    prose, blocks, unclosed = split_fences(text)
    if unclosed:
        report.error(rel, unclosed, "code fence is never closed")
    for pattern in (COMMENT, INLINE_CODE, BLOCK_MATH):
        prose = pattern.sub(blank, prose)
    prose = INLINE_MATH.sub(lambda m: m[1] or " ", prose)
    check_links(rel, note, prose, vault, report)
    for match in FOLDED.finditer(prose):
        line = prose.count("\n", 0, match.start()) + 1
        report.error(rel, line, "folded question/answer callout (answers should be visible)")
    check_paragraphs(rel, prose, first_line, limit, report)
    mermaid = [b for b in blocks if b.language == "mermaid"]
    for block in mermaid:
        check_mermaid_names(rel, block, report)
    return mermaid


def render(mmdc, config, code):
    """Render one block. Return (status, detail): ok, failed, or unavailable."""
    with tempfile.TemporaryDirectory() as folder:
        source, output = Path(folder, "a.mmd"), Path(folder, "a.svg")
        source.write_text(code, encoding="utf-8")
        command = [mmdc, "-i", str(source), "-o", str(output), "-q"]
        command += ["-p", config] if config else []
        try:
            result = subprocess.run(command, capture_output=True, text=True, timeout=RENDER_TIMEOUT)
        except subprocess.TimeoutExpired:
            return "failed", f"timed out after {RENDER_TIMEOUT}s"
        except OSError as problem:
            return "unavailable", str(problem)
    message = (result.stderr or result.stdout).strip()
    if result.returncode == 0:
        return "ok", ""
    if re.search(r"Could not find (Chrome|browser)|Failed to launch", message):
        return "unavailable", ("mmdc could not start a browser; set MMDC_PUPPETEER_CONFIG "
                               "to a config with executablePath")
    return "failed", " | ".join(message.splitlines()[:2])


def render_all(blocks, skip, report):
    """Render every block and return one line saying what was really rendered."""
    if not blocks:
        return "Mermaid: no blocks"
    if skip:
        return f"Mermaid: NOT rendered ({len(blocks)} blocks, --no-mermaid)"
    mmdc = shutil.which("mmdc")
    if not mmdc:
        return (f"Mermaid: NOT rendered ({len(blocks)} blocks) - "
                "install @mermaid-js/mermaid-cli for mmdc")
    config = os.environ.get("MMDC_PUPPETEER_CONFIG")
    first = render(mmdc, config, blocks[0][1].code)
    if first[0] == "unavailable":
        return f"Mermaid: NOT rendered ({len(blocks)} blocks) - {first[1]}"
    with ThreadPoolExecutor(RENDER_WORKERS) as pool:
        rest = pool.map(lambda item: render(mmdc, config, item[1].code), blocks[1:])
        results = [first, *rest]
    for (rel, block), (status, detail) in zip(blocks, results):
        if status != "ok":
            report.error(rel, block.line, f"mermaid did not render: {detail}")
    passed = sum(status == "ok" for status, _ in results)
    return (f"Mermaid: {passed} of {len(blocks)} blocks rendered with mmdc "
            "(Obsidian 1.15+ uses its own renderer, so confirm key diagrams in the app)")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("folder", help="folder of notes, or one note")
    parser.add_argument("--no-mermaid", action="store_true", help="skip Mermaid rendering")
    parser.add_argument("--max-sentences", type=int, default=3)
    args = parser.parse_args()

    target = Path(args.folder).expanduser().resolve()
    if not target.exists():
        parser.error(f"no such file or folder: {target}")
    root = target if target.is_dir() else target.parent
    if target.is_dir():
        notes = sorted(p for p in target.rglob("*.md")
                       if not any(part.startswith(".") or part == "node_modules"
                                  for part in p.relative_to(target).parts))
    else:
        notes = [target]
    if not notes:
        parser.error(f"no Markdown notes in {target}")

    vault, report, blocks = Vault(root), Report(), []
    for note in notes:
        rel = note.relative_to(root)
        blocks += [(rel, b) for b in check_note(note, rel, vault, args.max_sentences, report)]
    mermaid = render_all(blocks, args.no_mermaid, report)

    for label, items in (("ERROR", report.errors), ("warning", report.warnings)):
        for where, line, message in sorted(items):
            print(f"{label} {where}:{line}: {message}")
    print(f"{len(notes)} notes, vault root {vault.root}\n{mermaid}")
    print(f"errors: {len(report.errors)}, warnings: {len(report.warnings)}")
    sys.exit(1 if report.errors else 0)


if __name__ == "__main__":
    main()
