# Wikilinks and Embeds

```markdown
[[Note]]
[[Note|Readable label]]
[[Note#Heading]]
[[#Heading in this note]]
[[Note#^block-id]]
![[Note#Heading]]
![[assets/figure.svg|640]]
![[assets/ink-sketch.png#invert]]
```

- **Image width:** use one width throughout a vault. Read it from neighbouring notes and match it.
- **`#invert`** (Obsidian 1.16+) inverts an image in dark mode. Use it for black ink on a transparent background. SVGs made with this skill have a white background and don't need it.
- **Tables:** escape the alias separator: `[[Note\|Label]]`.

Link to prerequisites, related reasoning, and follow-up material, with a few words on the connection when it is not obvious. Embed a section only when it is genuinely shared; keep one calculation readable in one note.

## Resolution

- If several notes share a name, include enough of the path to identify the file. A bare `[[README]]` is risky in a multi-subject vault.
- Before editing a heading, search for links to it, then keep the heading or update those links.
- When a rename is authorised, update incoming links and embeds in the same pass.
