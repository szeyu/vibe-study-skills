---
name: obsidian-notes-creator
description: Create, improve, and audit Obsidian study notes. Use when turning lectures, PDFs, textbooks, or rough notes into Obsidian notes, when improving or organising an existing note, subject folder, or vault, and when checking notes for errors or broken links.
---

# Obsidian Notes Creator

Make notes accurate, easy for the intended reader to understand, and useful for solving unfamiliar problems. Match depth to the learner and the requested scope. Correct but hard-to-read notes are not finished.

These defaults hold everywhere unless the user says otherwise:

- Answers and solutions are directly visible, never folded.
- SVG figures have a white background.
- Every section, visual, analogy, table, and exercise is optional. Add one only when it teaches something the note does not already teach.

## 1. Inspect and choose the mode

- **Create:** identify the source, prerequisites, and learning objectives before choosing a structure.
- **Improve:** read the existing notes, neighbouring notes, assets, and vault instructions. Repair and deepen those files in place. Preserve filenames, folders, links, original dates, and useful author wording; rename or restructure only when the user asks or the task needs it.
- **Audit:** report specific gaps with file references and leave the notes unchanged.

**Know the reader.** State in one or two sentences who the reader is and what they already know (for example, "comfortable with Python and high-school algebra, new to this notation"). Ask the user when it is unclear and would change the writing.

For a folder-wide task, list every Markdown file first. Track each as unreviewed, reviewed unchanged, improved, or unresolved, with a short reason. Keep this record outside the notes.

Done when the mode, the reader, and the list of files in scope are settled.

## 2. Understand and plan

Identify missing reasoning, prerequisites, assumptions, definitions, and misleading claims. Distinguish source statements from derived examples and uncertain material. Keep citations beside the claims they support; page numbers, measurements, and results come only from the source or a real run.

Then read the guide for the shape you are writing:

- [Single note](references/structure/single-note.md): the standard note shape and template.
- [Scenario and case notes](references/structure/scenario-note.md): system-design scenarios and real-event case studies.
- [Multi-file notes](references/structure/multi-file.md): any task that covers or creates more than one note.
- [Index notes](references/structure/index-note.md): a folder's entry point, reading path, or Bases tracker.

Done when each planned note has one learning objective and every gap you found has a place to be fixed.

## 3. Write

Read [teaching style](references/writing/teaching-style.md) before writing any note. It covers plain sentences, concrete cases first, notation, mistakes, and page layout.

Read these when the note contains the thing they cover:

- [Examples and practice](references/writing/examples.md): worked examples, numbers from any source, or self-check questions.
- [Code](references/writing/code.md): deciding whether a note needs code, and any runnable block.
- [Mathematics](references/writing/intuition-first.md): formulas, derivations, or guarantees.
- [Analogies and bridges](references/writing/analogies.md): linking a new idea to a familiar one.
- [Comparisons](references/writing/comparisons.md): choosing between methods, or reporting evidence for one.
- [Diagrams and SVG](references/components/diagrams.md): any ASCII, Mermaid, or SVG visual.
- [Callouts and highlights](references/components/callouts.md): any callout, question, or coloured highlight.
- [Frontmatter](references/components/frontmatter.md): adding or editing properties.
- [Wikilinks and embeds](references/components/wikilinks.md): adding, renaming, or repairing links and images.

Done when every gap from step 2 is fixed or recorded as unresolved.

## 4. Verify

Run the bundled checker, using the full path to this skill's folder:

```bash
python3 <skill-dir>/scripts/check_notes.py <folder>
```

Fix every error. Fix each warning or give a reason to leave it. A clean run covers links, frontmatter, callouts, and Mermaid only, so continue with the [verification workflow](references/verification.md) for calculations, code, and figures, then the [quality checklist](references/quality-checklist.md).

Done when the checker reports no unexplained errors and every checklist item that applies has been checked.

## 5. Report

State the coverage, the substantive improvements, the checks you ran, and what remains unresolved. Keep reviewed, executed, and rendered as separate claims, and call a partial pass a partial pass.
