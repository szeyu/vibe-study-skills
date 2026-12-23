# Verification Workflow

Prefer the vault's own tooling where it exists. Keep temporary files outside the notes.

## 1. Run the checker

```bash
python3 <skill-dir>/scripts/check_notes.py <folder>
python3 <skill-dir>/scripts/check_notes.py <folder> --no-mermaid   # quick pass while editing
```

It uses only the Python standard library, and renders Mermaid through `mmdc` when that is installed. Read its last lines: they say how many diagrams were really rendered. If `mmdc` cannot start a browser, set `MMDC_PUPPETEER_CONFIG` to a JSON file such as `{"executablePath": "/path/to/chrome"}`.

| It checks | You still check |
|---|---|
| Links, headings, block IDs, and embeds exist | The link goes to the *right* place |
| Frontmatter closes; list properties are lists | Values are true and match the vault |
| Answers are unfolded; paragraphs are short | The writing is clear |
| Mermaid names and rendering | Order, numbers, and readability |
| | Mathematics, code output, SVGs, facts, external URLs |

If the note contains generated SVGs, also confirm they parse as XML.

## 2. Check in Obsidian itself

The Obsidian CLI (1.12+) asks the real app, so it is the best final check on links and appearance. It needs Settings → General → Command line interface turned on, and it acts on the user's open app: the first command launches Obsidian and `open` changes what is on screen. Ask before using it.

```bash
obsidian vault="<vault name>" unresolved verbose               # unresolved links and their notes
obsidian vault="<vault name>" open path="<folder>/<note>.md"
obsidian vault="<vault name>" dev:screenshot path=<file>.png    # then look at the image
```

`unresolved` covers the whole vault, so separate existing problems from ones you introduced. Without the CLI, report that the notes were not checked in Obsidian.

## 3. Mathematics and code

Recompute changed numeric examples with a small runnable check. Compare against an independent result; repeating the same expression proves nothing. For $2x+3=11$:

```python
from fractions import Fraction

x = Fraction(11 - 3, 2)
assert x == 4
assert 2 * x + 3 == 11
```

Fit the check to the note: put a claimed root back in the original equation, integrate the stated membership function, or test that a plotted point lies on its curve. Cover bounds, units, signs, and boundary cases. Use exact fractions where possible and justified tolerances otherwise.

Run the note's code, including a failure case that matters. Report "reviewed, not executed" when a runtime is unavailable.

## 4. Figures

- **Mermaid:** replay each changed diagram against the text. A diagram can render and still show an impossible order or a wrong number.
- **SVG:** render each changed figure and look at it at its embed size.
- **LaTeX:** a separate maths renderer catches syntax errors only. Obsidian 1.14+ uses MathJax 4.

When a tool is unavailable, use an alternative and describe its limits in the report.
