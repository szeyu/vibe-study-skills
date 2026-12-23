# Analogies and Bridges

Use a familiar mechanism when it makes an unfamiliar one easier to reason about. A direct example, derivation, or small trace may be clearer.

## Analogies: three parts

1. Describe the familiar situation briefly.
2. Map its relevant objects and operations to the technical concept.
3. Name the point where the analogy stops being reliable, then return to the exact definition.

For a FIFO queue, a line of customers maps arrival to enqueue and serving the front customer to dequeue. Unlike people, stored values do not decide to leave or change order.

| Need | Pattern | Check |
|---|---|---|
| Explain a data structure | Familiar objects mapped to stored values and operations | Does ownership, order, or mutability differ? |
| Explain a mechanism | Same concrete case before and after applying it | Is the improvement conditional rather than guaranteed? |
| Introduce abstraction | Everyday case, mapping, formal version | Did the analogy import an unstated assumption? |

State effects at their real strength: "slow updates help keep comparisons consistent", where "guarantee comparability" would overclaim.

## Bridges from what the reader already knows

Often the best comparison is something the reader has already studied: a programming language, an earlier course, or familiar maths. Put the two side by side and name the difference, because an unmarked gap misleads.

| Familiar | New | Where it differs |
|---|---|---|
| Python `list` | NumPy array | One type per array; `+` adds element by element instead of joining lists |
| Classical set: in or out | Fuzzy set | Membership is a degree between 0 and 1, so "partly in" is allowed |
| Grading a test by counting wrong answers | Cross-entropy loss | Confident wrong answers cost far more than unsure ones |

A format that works well: **"Habit you already have → what happens here → the right way here."**

Explain signs, logarithms, and inverses as mathematics, with their domains, rather than by analogy.
