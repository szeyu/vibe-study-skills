# Frontmatter

Follow the vault's existing property conventions. Preserve creation dates, aliases, tags, and user-maintained fields.

For a new note, a small block is enough:

```yaml
---
tags:
  - subject/topic
date: YYYY-MM-DD
---
```

- **Lists:** `tags`, `aliases`, and `cssclasses` must be lists. Obsidian 1.9+ ignores a plain text value and the old singular names `tag`, `alias`, and `cssclass`.
- **Dates:** use the actual creation date. Change an updated date only if the vault has one and the content changed substantively.
- **Status:** a review status must reflect checks actually performed.
- **Links:** quote wikilinks in properties, for example `prerequisites: ["[[Foundations]]"]`.
- **Types:** keep a property's name and type the same across related notes. Search and [Bases](../structure/index-note.md#bases-trackers) depend on it.
- **Tags and aliases:** reuse the vault's tags; add an alias only when it helps find the note.

Source metadata can complement citations beside the claims, but does not replace them.
