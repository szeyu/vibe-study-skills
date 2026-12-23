# Worked Examples and Practice

A brief illustration can clarify a definition; a worked problem needs enough detail to reproduce its answer.

## Complete worked example

1. **Givens and goal:** all data, rules, initial values, units, and requested output.
2. **Assumptions:** distinguish supplied facts from illustrative values you chose.
3. **Method and applicability:** why this method applies and which conditions it needs.
4. **Steps:** substitutions, intermediate results, and explanations at difficult transitions.
5. **Result and interpretation:** precision, units, and what the answer means.
6. **Independent check:** substitution, bounds, an alternative calculation, or an executable assertion.

For $2x+3=11$: subtracting $3$ gives $2x=8$, hence $x=4$. Check: $2(4)+3=11$. Changing the right side to $12$ gives $4.5$, so integer answers were never an assumption of the method.

A result is only as complete as its inputs. A numeric fuzzy-system output, for example, needs the rule base, membership functions, operators, and defuzzification convention. Label your own completion of a lecture problem as yours. Use exact values where practical and round only the final presentation.

For core methods, include a normal case and a relevant boundary or failure case.

### Narrate the thinking

Show *why* each step is taken. The reader needs the decision as well as the arithmetic.

> **Step 2.** The error went *up* after this update, so the step was too big. → Halve the learning rate to 0.05 and try again.

Useful cues: "We do this because…", "Notice that…", "A common wrong move here is…", "Does this make sense?".

## Say where every number comes from

A reader can't tell a measured figure from a guess unless the note says so. Tag numbers that aren't plain definitions:

| Tag | Use for | Example |
|---|---|---|
| (reported) | taken from a cited source | "~3 h halt (reported)" |
| (own calculation) | derived in the note or by code | "8 Gb/s (own calculation)" |
| (assumed) | an illustrative input chosen for the example | "200-byte messages (assumed)" |

Numbers from code come from a real run; see [code](code.md).

**Currency:** Obsidian reads `$` as the start of maths. Write `\$40` or use the unit name (`USD 40`, `RM 5`).

## Practice that makes the reader think

Recall questions ("What is X?") test memory. Prefer:

| Type | Example |
|---|---|
| Predict, then check | "Before running: will accuracy go up or down if we remove the stop words? Why?" |
| Spot the bug | Give a short wrong solution; ask for the first wrong step. |
| Read it aloud | Translate notation or code into plain words. |
| Change one thing | "What changes if the threshold moves from 0.5 to 0.8?" |
| Choose the method | "Which of these two methods fits this problem, and why not the other?" |
| Find the assumption | "Which assumption permits this step?" |

Order questions from easy to hard and format them as [self-check callouts](../components/callouts.md#self-check-questions). An answer that needs more than about three short sentences means the question should be split, or the explanation belongs in the note body.
