# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this
project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- `knowledge/`: the pattern ledger - `README.md` for the entry format and rules,
  `patterns.md` for the mechanisms themselves, seeded from the three worked cases.
- `docs/PROGRAM.md`: design note for the long-horizon layer - multiple task lines,
  decision register, assumption ledger, review cadence, decay rules.

### Changed

- Wording across README, SKILL.md and NOTICE rewritten as a shared skill rather than a
  product: no hero copy, no comparison marketing, no trademark claims, and only the CI badge
  kept.
- Examples reframed as demonstrations of how a question is handled, not showcases of
  famous solutions. README, roadmap and contributor guidance now describe them that way.
- The 10-point rubric and its worked scoring example are gone. A number said nothing about
  whether the reasoning would transfer, which is the question that matters; the reuse check
  replaced it, and measuring moved to whether a pattern is carried over.

### Planned
- Remaining example files: Apollo mission architecture, Dyson cyclonic vacuum, Apple
  product simplification, Toyota Production System, Amazon fulfillment architecture,
  network flow optimization.
- Evaluation set of twelve prompts, including four that should not trigger the skill.
- Published results in `docs/`, including the cases the framework handled badly.

## [0.9.0] - 2026-12-03

Initial public beta (0.9.0-beta): the seven-stage journey, the seven disciplines, three
worked examples, and repository scaffolding.

### Added

- `SKILL.md` with valid frontmatter (`name`, trigger-bearing `description`) and the
  seven-stage journey: challenge, observation, constraint discovery,
  direction selection, construction, decision, outcome.
- **The test a journey must pass**: six questions a finished construction must answer -
  how it was developed, which assumptions, what alternatives, how it is modified later,
  how it is explained to others, how it is reused.
- **Seven disciplines** as the framework's foundation, each with a mental model and an
  evidence standard: mathematics (proof, abstraction, verification), physics (observe,
  model, validate), engineering (requirements, constraints, trade-offs), supply chain
  (flow, bottlenecks, optimization), business strategy (market, competition,
  positioning), finance (risk, return, liquidity), programming (design, implementation,
  maintenance).
- `frameworks/domains.md`: each lens with core question, evidence standard,
  characteristic move, characteristic failure, where it concentrates the work, plus a
  micro-case per discipline.
- `frameworks/design-journey.md`: seven stages in full, with failure signals, the
  reframe rule, which stage carries the weight per lens, and progressive disclosure.
- `frameworks/visual-thinking.md`: sketches, system maps, decision trees, process flows,
  architecture layouts and whiteboard diagrams, with sizing rules and failure modes.
- `frameworks/decision-rules.md`: evidence standards by domain, constraint taxonomy,
  five elimination tests, assumption discipline, the decision statement, a rule for
  disagreement between lenses, and a 5-criterion, 10-point rubric with a worked 1/10
  scoring example.
- `templates/design-journey-template.md`: working sheet across the seven stages, with an
  audit pass.
- Three worked examples: `examples/robotics-gripper.md` (the canonical reframe),
  `examples/louvre-pyramid.md` and `examples/spacex-engine-clustering.md`.
- `scripts/validate.py` and `.github/workflows/validate.yml`: frontmatter, version
  consistency and relative-link checks on every push.
- `.gitattributes` (LF normalization), `.gitignore`, `CITATION.cff`, `ROADMAP.md`,
  `CONTRIBUTING.md`, `SECURITY.md`, `docs/VISION.md`.

### Charter

- MIT license covering the skill, documentation, examples and scripts. Free to use,
  adapt, redistribute and ship commercially, with the copyright notice retained.
- Knowledge-sharing stance: the project claims no ownership of the disciplines, theories
  or public knowledge behind its thinking models.
- No warranty. The framework assists human decision-makers and does not replace
  engineering validation, regulatory compliance, financial, legal or safety review.
  See [NOTICE.md](NOTICE.md).
