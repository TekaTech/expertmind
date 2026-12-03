# ExpertMind

A skill for AI agents that works a complex question through seven stages - challenge,
observation, constraint discovery, direction selection, construction, decision, outcome -
after naming the discipline whose mental model governs it.

It is a method, shared for use, not a product. The point is that the reasoning behind a
solution stays visible long enough to be checked, modified, explained to someone else,
and reused on the next project. The user makes the decision; the skill makes the
construction traceable.

[![validate](https://github.com/TekaTech/expertmind/actions/workflows/validate.yml/badge.svg)](https://github.com/TekaTech/expertmind/actions/workflows/validate.yml)

## What the output contains

- the lens, and the mental model it imposes on the question
- two to four observations at that lens's evidence standard
- the constraint that actually binds
- the directions that were filtered, and the test each failed
- a causal mechanism, and how it would be verified
- a recommendation with its cost, what changes if an assumption breaks, and the criteria that belong to the user

## The seven stages

```mermaid
flowchart TD
    A["1 · Challenge<br/><small>the problem, and what good means</small>"] --> B["2 · Observation<br/><small>lens + what is true</small>"]
    B --> C["3 · Constraint Discovery<br/><small>hard, soft, latent, decisive</small>"]
    C --> D["4 · Direction Selection<br/><small>filter weak paths</small>"]
    D --> E["5 · Construction<br/><small>mechanism, sequence, verification</small>"]
    E --> F["6 · Decision<br/><small>recommendation, cost, modifiability</small>"]
    F --> G["7 · Outcome<br/><small>first move, falsifier, transfer</small>"]
```

Stages 4 and 5 are the part most answers skip and the part that makes a solution explainable
a year later. Stage 2 carries most of the value: naming the lens, and reframing the question
when its premise is wrong.

The stage protocol, with budgets and failure signals for each stage, is in
[frameworks/design-journey.md](frameworks/design-journey.md).

## The seven lenses

| Domain | Mental model | Evidence it demands |
|---|---|---|
| Mathematics | Proof · Abstraction · Verification | derivation, invariant, constructed counterexample |
| Physics | Observe · Model · Validate | measurement, falsification attempt |
| Engineering | Requirements · Constraints · Trade-offs | traced requirement, stated margin, failure mode |
| Supply chain | Flow · Bottlenecks · Optimization | throughput, lead time, WIP, capacity |
| Business strategy | Market · Competition · Positioning | willingness to pay, competitor asymmetry, unit economics |
| Finance | Risk · Return · Liquidity | dated cash schedule, absolute downside |
| Programming | Design · Implementation · Maintenance | measured change cost, coupling, production failures |

Real questions usually span several lenses. The skill asks for one lead and at most two
supporting, plus which one is decisive when they disagree - and does not average them.

Each lens, with its characteristic move and characteristic failure, is in
[frameworks/domains.md](frameworks/domains.md).

## How a question is handled

Take the question *"how many fingers should a fruit-serving robot have?"* The skill does
not answer with a number:

- **Observation.** The robot is not handling fingers; it is handling fruit. The count is
  an output of the design, not an input.
- **Constraint.** Fruit is soft, irregular and easily damaged, and the damage is
  irreversible. Contact pressure and peak force become the design variables.
- **Construction.** Work out the handling first, then the gripper requirements. Three
  contacts is the smallest count that resists rotation under an unknown orientation.
- **Decision.** Start with a compliant three-contact design and put the next investment
  into sensing before adding fingers.

Full version: [examples/robotics-gripper.md](examples/robotics-gripper.md). Other worked
answers are in [examples/](examples/); they demonstrate the handling, not the subject
matter.

## Install

The skill is a folder containing `SKILL.md` at its root. Name the folder `expertmind` so
it matches the `name` field in the frontmatter.

Personal, available in every project:

```bash
git clone https://github.com/TekaTech/expertmind.git ~/.claude/skills/expertmind
```

Project-scoped, committed with the repository it serves:

```bash
mkdir -p .claude/skills
git clone https://github.com/TekaTech/expertmind.git .claude/skills/expertmind
```

For Claude.ai and desktop apps, download the repository as a ZIP, check that `SKILL.md`
sits at the archive root, and upload it under **Settings → Capabilities → Skills**.

Any host that reads `SKILL.md` with YAML frontmatter (`name` + `description`) can run it
unchanged. There are no tool calls, scripts or dependencies in the skill body.

## Usage

Give it a question with real constraints. It is not built for lookups.

Does not fire on:

> "What's the flag to make rsync preserve hard links?"

> "Summarize this contract."

Fires on:

> *Engineering.* "Our checkout service holds 400 rps at peak and the database is the
> bottleneck. Replicas make reads cheaper but the writes still queue behind one primary.
> Two engineers, six weeks. What do we do?"

> *Business strategy.* "We're a two-person team entering a market dominated by an
> incumbent with 200 salespeople. Which segment can we actually hold?"

> *Finance.* "This contract is profitable on paper but pays in 120 days while our
> suppliers want 30. Do we take it?"

The same seven stages produce a different answer in each case, because the lens changes
what counts as an observation.

## What is in the repository

```
expertmind/
├── SKILL.md                          # the skill
├── README.md
├── CHANGELOG.md
├── LICENSE                           # MIT
├── NOTICE.md                         # limits, disclaimers, data handling
├── CITATION.cff
├── CONTRIBUTING.md
├── ROADMAP.md
├── SECURITY.md
├── .github/workflows/validate.yml
├── docs/
│   ├── VISION.md                   # why the path matters
│   └── PROGRAM.md                  # design note: long-horizon layer (draft)
├── frameworks/
│   ├── domains.md                  # seven lenses, evidence standards, micro-cases
│   ├── design-journey.md           # seven stages, with failure signals
│   ├── decision-rules.md           # tests, assumptions, rubric
│   └── visual-thinking.md          # diagram formats and conventions
├── templates/
│   └── design-journey-template.md  # working sheet
├── examples/
│   ├── robotics-gripper.md
│   ├── louvre-pyramid.md
│   └── spacex-engine-clustering.md
└── scripts/
    └── validate.py                 # frontmatter, version and link checks
```

`SKILL.md` is deliberately short. Detail lives in `frameworks/` and is read when it is
needed, which keeps the skill cheap to load.

## How a construction is scored

Five criteria, two points each, out of ten. The rubric, with a worked scoring example, is
in [frameworks/decision-rules.md](frameworks/decision-rules.md).

1. Observation and lens - the lens is named, and an observation reframes or measures something real.
2. Decisive constraint - the binding one, not the convenient one.
3. Direction selection - a weak path is filtered on a named test.
4. Construction and verification - a causal mechanism plus the lens's own falsifier.
5. Decision and modifiability - cost, what changes if the assumption breaks, criteria handed back.

## Contributing

Example proposals and corrections are welcome. [CONTRIBUTING.md](CONTRIBUTING.md) gives the
required shape, the sourcing standard, and the license terms for contributions.

## Status

v0.9.0 beta, experimental. Version is kept in step across `SKILL.md`, `CHANGELOG.md` and
`CITATION.cff`; the validator fails if they drift.

## Shared, not owned

This is a shared skill. The project claims no ownership of the disciplines, their mental
models, or the public knowledge that inspired them - those belong to their fields. What is
offered here is the assembly: the seven stages, the evidence standards attached to each
lens, and the requirement that a solution stay modifiable and explainable.

MIT licensed, so it can be used, adapted, taught and shipped inside commercial work with
the copyright notice kept. No warranty - it assists a human decision-maker and is not a
substitute for engineering validation, regulatory compliance, or legal, financial and
safety review. See [NOTICE.md](NOTICE.md) and [LICENSE](LICENSE).

If you cite it:

> Qiu, J. (2026). *ExpertMind* (v0.9.0-beta) [Computer software].

Metadata: [CITATION.cff](CITATION.cff).
