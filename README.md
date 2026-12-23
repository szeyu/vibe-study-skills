# 📚 Obsidian Notes Creator

An AI skill for creating high-quality Obsidian study notes — with rich analogies, diagrams, and structured explanations that genuinely teach.

---

## What It Does

The `obsidian-notes-creator` skill transforms source material (lecture slides, PDFs, textbooks, rough notes) into polished Obsidian markdown. It knows how to:

- Write **intuition-first** explanations with complete worked examples
- Use **analogies** where helpful, explaining their limits
- Choose suitable **ASCII, Mermaid, or SVG visuals**, with white SVG backgrounds
- Use **Obsidian callouts** purposefully, keeping solutions visible
- Use **newer Obsidian features** where they help: Bases trackers, highlight colours, and CLI checks
- Create or improve **single notes and topic sets**, preserving existing folders
- **Check a folder** for broken links, missing headings, bad properties, and diagrams that fail to render

---

## See It In Action

Real notes produced by the skill, showing its three visual styles:

**Embedded SVG — data figures** (a correlation-regime heatmap)

![Correlation heatmap study note with an embedded SVG](assets/example-svg-heatmap.webp)

**Mermaid — processes & cycles** (the CBR 4R model)

![Study note with a Mermaid cycle diagram](assets/example-mermaid-cycle.webp)

**ASCII + callouts — side-by-side contrast** (DFT vs DCT)

![Study note with an ASCII side-by-side diagram and a callout](assets/example-ascii-compare.webp)

---

## Installation

```bash
npx skills add https://github.com/szeyu/vibe-study-skills
```

---

## Usage

Just describe what you need:

- *"Create study notes from this lecture on contrastive learning"*
- *"Turn these rough notes on MoCo into an Obsidian note with analogies"*
- *"Organise my ML notes into a multi-file structure"*
- *"Generate a note for self-supervised learning with diagrams and examples"*
- *"Audit my statistics folder and list what needs fixing"*

---

## Skill Structure

```
skills/obsidian-notes-creator/
├── SKILL.md
├── scripts/
│   └── check_notes.py      ← run on a folder: links, headings, properties, folded answers, Mermaid
└── references/
    ├── components/         ← Obsidian syntax (callouts and highlights, diagrams, frontmatter, wikilinks)
    ├── writing/            ← How to write content that teaches (style, examples, code, maths, analogies, comparisons)
    ├── structure/          ← When to split into multiple files, templates (incl. scenario, case, and index notes)
    ├── quality-checklist.md
    └── verification.md
```

---

## Checking Notes Yourself

The checker needs only Python 3. Install [mermaid-cli](https://github.com/mermaid-js/mermaid-cli) as well if you want diagrams rendered.

```bash
python3 skills/obsidian-notes-creator/scripts/check_notes.py path/to/notes
```

---

## License

Apache License 2.0 — see [LICENSE](LICENSE)
