# Roadmap

Scope is a feature. Items move only when they leave a later construction better founded or more honest.

## v0.9 beta - shipped 2026-12-03

- [x] Seven-stage journey
- [x] Seven disciplines with mental models and evidence standards
- [x] The six-question test every construction must pass
- [x] Visual-thinking formats and conventions
- [x] Budgets, anti-patterns, pre-send self-check
- [x] Pattern ledger, seeded from the three worked examples
- [x] Three worked examples: gripper, Louvre, SpaceX
- [x] Validator and CI

## v1.0 - examples across the disciplines

Acceptance for each example: declares its lens, applies that lens's evidence standard,
filters at least one direction on a named test, answers the modifiability question, and leaves
a ledger entry behind.

- [ ] **Apollo mission architecture** - engineering: mode selection under mass and
      redundancy constraints
- [ ] **Dyson cyclonic vacuum** - product: iteration driven by a single performance
      constraint
- [ ] **Apple product simplification** - product: removing features as constraint
      discovery
- [ ] **Toyota Production System** - operations: the bottleneck moves
- [ ] **Amazon fulfillment architecture** - operations: network design under promise-time
      constraints
- [ ] **Network flow optimization** - operations: induced demand as the decisive
      constraint

## v1.1 - the long-horizon layer

The step from answering one question to supporting a program: several task lines in
parallel, decisions that outlive the session, assumptions that expire, context read back
from files rather than assumed. Design note in [docs/PROGRAM.md](docs/PROGRAM.md).

- [ ] Define the artifact set (`program.md`, `lines/`, `decisions.md`, `assumptions.md`)
- [ ] Write the open / close / review cadence as executable instructions
- [ ] Attention policy: one line advances per session, the rest are reported
- [ ] Decay rules so an expired assumption cannot silently drive a decision
- [ ] Degraded mode for hosts that cannot write files
- [ ] Acceptance test: a non-participant reconstructs the program from the files in ten
      minutes

## v1.2 - evaluation

- [ ] Twelve-prompt set: four that should trigger, four that should not, four that are
      multi-discipline
- [ ] Reuse trial: the same shape submitted twice, months apart, expecting the mechanism to
      be carried over rather than re-invented
- [ ] Ledger growth: entries per case, and how many entries are cited in a later answer
- [ ] Published results in `docs/`, including failures

## v1.3 - portability

- [ ] Adapter notes for hosts with different skill formats
- [ ] Compact variant of the engine for small-context models
- [ ] Optional reference loading for context-constrained hosts

## Non-goals

- A chatbot, a service, or a hosted product.
- Domain packs that substitute for a licensed professional - that is expert substitution,
  which the framework explicitly declines.
- Exposing model reasoning. The path is the solution's structure, not a transcript.
- A decision engine. The framework recommends and hands the decision back.
- Prompt-injection surface: the skill will not read external content to decide what to do.
