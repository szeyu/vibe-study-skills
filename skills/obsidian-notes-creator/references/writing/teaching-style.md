# Teaching Style: Notes a Beginner Can Follow

A correct note can still be unreadable. This guide covers how quickly the reader grasps the idea and whether they can follow each step. When rigour and readability pull apart, keep the content correct and move the fine print later.

## Pitch to the reader

- Build every explanation on what the reader already knows.
- Define anything beyond that level the first time it appears.
- Pitch depth to the reader, not to the source. A textbook written for experts needs translating, not copying.
- Say in the first few lines what the topic is and why it matters.

## Write plainly

| Rule | Instead of | Write |
|---|---|---|
| One idea per sentence | "The kernel, which is learned during training and shared across positions, produces a feature map whose size depends on stride and padding." | "The kernel is a small grid of weights. It slides across the image. The same kernel is used at every position." |
| Define on first use | "Apply the defuzzification step." | "Defuzzification turns a fuzzy answer ('fairly hot') back into one number (31 °C)." |
| Plain verbs over stacked nouns | "Gradient magnitude attenuation occurs" | "The gradient gets smaller" |
| Example right after each claim | "Stemming may conflate distinct words." | "Stemming may merge different words: *university* and *universe* both become *univers*." |
| Bold a key term once, where it is defined | bolding every mention | **Learning rate** once, plain afterwards |

Limits:

- About 25 words per sentence, with at most two technical terms.
- Three short sentences per paragraph and per answer. When it runs longer, split it or turn the parallel parts into a table.

## Concrete before abstract

Show two or three specific cases with real numbers. Let the reader notice what they share. Then name the pattern and give the general rule.

> Bisection on $f(x)=x^2-2$ over $[1,2]$: midpoint $1.5$, $f(1.5)=0.25>0$, so keep $[1,1.5]$. Midpoint $1.25$, $f(1.25)=-0.44<0$, so keep $[1.25,1.5]$. *Pattern:* keep the half where the sign changes. *Rule:* if $f(a)f(m)<0$ keep $[a,m]$, else keep $[m,b]$.

A formula met after the examples reads as a summary. Met first, it reads as a wall.

## Build it before the shortcut

When a tool hides work (a library call, a closed-form formula, a named algorithm), let the reader do the work once by hand, then show the shortcut. The shortcut then feels like a convenience, and the reader can check it.

- Convolution on a 3×3 grid by hand → then `conv2d`.
- TF-IDF on three short sentences → then `TfidfVectorizer`.
- Summing a series term by term → then the closed form.

## Teach the reader to read the notation

Students often understand the idea but cannot read the symbols. Give a symbol decoder:

| Symbol | Say it | Means | Example |
|---|---|---|---|
| $\sum_{i=1}^{n} w_i x_i$ | "add up, for each $i$, weight times input" | weighted sum | $w=(2,1),\ x=(3,4) \Rightarrow 2\cdot3+1\cdot4=10$ |
| $\mu_A(x)$ | "membership of $x$ in $A$" | how much $x$ belongs to fuzzy set $A$, from 0 to 1 | $\mu_{\text{hot}}(31)=0.7$ |
| $\arg\max_c P(c\mid d)$ | "the class $c$ that makes the probability largest" | pick the best label | the label with the highest score wins |

## Show the mistakes

Readers learn as much from what goes wrong as from what goes right. Where a mistake is likely, use the form that fits:

- **One likely misconception:** a "You might think X — actually Y" pair.
- **Several mistakes:** a Common mistakes table.
- **Limits of the method:** inputs that break it and what it cannot do.

| Mistake | What happens | Fix |
|---|---|---|
| Normalise test data with its own mean | Test scores look better than reality | Use the training mean and standard deviation |
| Forget to reset the gradient each step | Updates grow and training diverges | Zero the gradient before each backward pass |

## Layer the depth

- The main explanation covers the normal case cleanly.
- Conditions that **change the answer** in normal use stay in the main text, beside the result.
- Rare edge conditions, proofs, history, and implementation subtleties go to **Going deeper**.

The simplified first pass must agree with the precise version that follows.

## Lay out the page so the eye can find things

The most common problem is cramming: one bullet holding a bold label, an explanation, inline code, a result, and a link.

| Messy | Clean |
|---|---|
| `- **Infinite lists.** take 5 [1..] gives [1,2,3,4,5]; only what you ask for is computed. See [[Laziness]].` | A table row: Feature \| Example → result \| Python equivalent \| Learn more |
| Runs of `**Plain English:** …` / `**The fix:** …` paragraphs | The same small structure every time: code block, a one-line "What it means" callout, a "The fix" callout with code |
| A wall of bold bullets under "Going deeper" | A table (Topic \| In short \| Learn more) or short `###` sub-headings |
| One paragraph listing parallel ideas ("A recipe is…, a spreadsheet is…, a detective is…") | A table or a bullet per idea, so each can be compared at a glance |

- **Items that share the same parts** go in a table. Keep cells short: at most two lines with `<br>`, about 15 words in side sections.
- **Parallel ideas** (analogies, options, steps, cases) each get their own bullet or row; steps get numbers.
- **One idea per bullet.** Put code and its result on their own line: `expr` → `result`, or a code block for definitions.
- **Links go last:** at the end of the item, in a "Learn more" column, or in the Related section.
- **Repeated sections look identical.** If a note has five "mistake" entries, each uses the same layout.
- **Bold** marks the key term only. The opening line of an In a nutshell box is the one bold sentence.

## Final pass: read it as the beginner

Re-read each note as the intended reader, top to bottom. Fix every place where you must scroll back, meet an undefined term, reach a paragraph with no example, or lose the main path to a caveat.
