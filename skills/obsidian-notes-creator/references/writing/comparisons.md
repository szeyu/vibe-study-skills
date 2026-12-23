# Comparisons That Support Decisions

Compare methods when a learner might confuse them or needs to choose between them. Use a sentence for one distinction and a table for several.

Useful dimensions: purpose, assumptions, inputs, output, guarantee, failure mode, and cost under a stated model. Lead with the distinction that affects the learner's decision. Where the answer depends on conditions, write the condition in place of a checkmark.

For example, bisection maintains a sign-changing bracket for a continuous function, whereas Newton iteration needs a usable derivative at each step and can fail from an unsuitable starting point. "Newton is faster" is misleading without its local convergence assumptions.

When possible, apply both methods to the same problem and stopping criterion, then explain why they behave differently. Separate measured runtime from asymptotic work and iteration counts.

## Evidence discipline

- Give empirical numbers with their source and setup: dataset, metric, and configuration. Tag them as in [examples](examples.md#say-where-every-number-comes-from).
- Limit a "best parameter" claim to the experiment that showed it.
- Draw a generalisation arrow only when the inclusion holds under stated constraints. Related methods need not form a hierarchy.
- When the table alone does not settle the choice, add one sentence with the practical decision.
