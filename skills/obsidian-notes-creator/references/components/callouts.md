# Callouts and Highlights

Use callouts to set apart a warning, question, example, or optional aside. Core explanations and long derivations belong in normal Markdown.

```markdown
> [!warning] Check the assumptions
> A convergence guarantee applies only under its stated conditions.

> [!example] Worked calculation
> Give the data, reasoning, result, and check.
```

| Type | Use for |
|---|---|
| `[!abstract]` | the In a nutshell box |
| `[!note]` | context |
| `[!tip]` | a useful shortcut |
| `[!caution]` | a common mistake |
| `[!quote]` | an attributed quotation |

Choose by meaning; themes style the colours differently. Keep the `> ` prefix on every line of a callout, including blank lines and code fences. Nest at most one level.

## Self-check questions

Put each question in a `[!question]` callout with its answer in a nested `[!success] Answer` callout, both without folding markers:

```markdown
> [!question] Q1 · What changes at the boundary?
>
> > [!success] Answer
> > Explain directly here.
```

Number questions `Q1 ·`, `Q2 ·` when a section has more than one. Use this one format in every note.

## Folding

`[!question]-` starts collapsed and `[!question]+` starts open but can be folded. Leave both markers off answers and solutions, so the reader sees them directly. Fold them only when the user asks for hidden-answer practice; the checker will then report them, which is expected.

The one box folded by default is **Before you read** (`[!info]-`). It is a term lookup, and folding keeps the note's opening short.

## Highlights

`==text==` highlights in the theme's default colour. Obsidian 1.14+ adds six colours through an emoji straight after the opening marks:

```markdown
==🔴Common trap==  ==🟢Safe to rely on==  ==🔵Definition==
```

The colours are 🔴 🟠 🟡 🟢 🔵 🟣. Use them only if the vault already does or the user asks. Give each colour one meaning across the vault, keep to two or three, and make sure the text still makes sense without the colour: older versions and other apps show the emoji as plain text.
