# Contributing

Improvements are welcome. This repository holds a framework, so a contribution is judged
on whether it makes a construction more defensible - not on whether it adds volume.

Read [LICENSE](LICENSE) first. It is MIT - fork, adapt and redistribute freely, including
commercially. "ExpertMind" and "Design Journey Engine" are names of the project; a derived
work may reuse the content but should not present itself as the same product.

## What is welcome

- A new **example** in the shape defined below, especially one covering a discipline or domain
  the library does not yet reach.
- A correction to an example: a constraint that was actually decisive, a direction that is
  misattributed, a figure that is wrong.
- A sharper **evidence standard** or a failure signal in `frameworks/`.
- A discipline whose mental model is missing or misdescribed.
- A diagram format that belongs in `frameworks/visual-thinking.md`.
- A validator check that catches a real defect.

## What is not

- New runtime dependencies. The skill must stay static text with no tool calls.
- Domain packs that substitute for a licensed professional - see the non-goals in
  [ROADMAP.md](ROADMAP.md).
- Prompt fragments without a stage or a lens they belong to.
- Restating the framework in new words.

## Shape of an example

Every example declares its lens on the first line, then follows seven headings in order:

```
**Lens:** Engineering (requirements · constraints · trade-offs)
```

1. `## 1. Challenge` - the problem in the operator's terms, plus what good looks like.
2. `## 2. Observation` - the lens, then two to four findings at that lens's evidence
   standard. Include the reframe if the question's premise is wrong.
3. `## 3. Constraint discovery` - hard/soft/latent, then the decisive constraint with
   the word *because*.
4. `## 4. Direction selection` - at least two directions filtered, each with the test it
   fails.
5. `## 5. Construction` - mechanism, sequence (what must be true first), verification.
6. `## 6. Decision` - recommendation, cost, what changes if the assumption breaks,
   criteria returned to the decision-maker.
7. `## 7. Outcome` - first move, falsifier, and what transfers.

End every example with a disclaiming line making clear it is a simplified reconstruction, not
a record, and that named organisations are unaffiliated.

## Sourcing standard

- Prefer public, checkable sources. Link them in the pull request description, not in the
  example body - the body stays narrative.
- Do not invent figures, dates or quantities. If a number is approximate, write
  "approximately" or give a range.
- If the historical record is disputed or the reasoning is inferred, say so in the
  disclaimer line and keep the inference explicit ("the likely reason was ...").
- Claims about a living organisation or person must be factual, neutral and verifiable.
- A finding must meet the evidence standard of the lens the example declares. Anecdote is
  not a finding in finance, engineering or physics.
- The project claims no ownership of the disciplines or public knowledge it draws on;
  cite the field, not the framework, for the ideas themselves.

## Voice

Third person for cases; second person for protocol documents. No marketing adjectives
("powerful", "revolutionary"). Declarative sentences. American or British spelling is fine
as long as a file is internally consistent.

## Pull request checklist

- [ ] `python scripts/validate.py` passes
- [ ] File follows the shape above and declares its lens
- [ ] No new dependency, tool call or network access
- [ ] `CHANGELOG.md` updated under `## [Unreleased]`
- [ ] Version bumped in `SKILL.md`, `CHANGELOG.md` and `CITATION.cff` together if the
      protocol changed
- [ ] Rubric score of the touched example is 8 or above, and the score is stated in the pull
      request

## License for contributions

By opening a pull request you agree that your contribution is licensed under the
repository's MIT License (see [LICENSE](LICENSE)). You keep credit in the changelog.

## Conduct

Technical disagreement is expected and useful. Critique the reasoning, not the person.
Contributions that are dismissive, discriminatory or hostile are closed without discussion.
