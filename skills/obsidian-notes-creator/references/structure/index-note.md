# Index Notes

An index helps the reader choose where to start and where to go next. Update the existing index instead of creating a competing guide.

Include a short scope statement, meaningful groups of links, and prerequisites where needed. Add a concept map only when relationships are clearer visually than in the link list. A glossary or summary should not duplicate the detailed notes.

```markdown
# Subject

What this collection covers and what the reader should be able to do.

## Start here

| Note | After this you will be able to… |
|---|---|
| [[Subject/01 Foundations\|01 · Foundations]] | read the notation used throughout |
| [[Subject/02 Method A\|02 · Method A]] | solve a basic problem by hand |

## Methods

- [[Subject/Method A|Method A]] — when to use it and its worked example.
```

The paths are illustrative: replace them with existing, resolvable notes. Finish the index after the content is known; a planning skeleton may be useful earlier for a new collection. Do not mark topics complete just because their files exist. Preserve established date conventions.

## Bases trackers

A base (Obsidian 1.9+) is a live table of notes built from their properties. Offer one when the user wants to filter or track many notes, such as revision status, and the notes already share consistent [properties](../components/frontmatter.md). A hand-written **Start here** table is still better for a reading path, because it explains the order.

Embed it in the index as a `base` code block:

```base
filters:
  and:
    - file.inFolder("Subject")
    - file.name != this.file.name
views:
  - type: table
    name: Revision
    order:
      - file.name
      - status
      - date
```

- Without `filters`, a base lists every file in the vault.
- `this` is the note that embeds the base, so the index leaves itself out.
- Name only properties the notes really have. Keep important links in plain Markdown too, since other apps show a base as raw code.
