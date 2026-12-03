# ExpertMind

A skill for AI agents that works a complex question through seven stages - challenge,
observation, constraint discovery, direction selection, construction, decision, outcome -
after naming the discipline whose mental model governs it.

It is a method, shared for use, not a product. What it produces is a route through the
question: the stages taken, the directions dropped, and the reason each one was dropped. A
reader can follow that route, disagree with a turn on it, or pick it up months later and
keep going. What it leaves behind is know-how, not only an answer. The decision stays with
the person.

[![validate](https://github.com/TekaTech/expertmind/actions/workflows/validate.yml/badge.svg)](https://github.com/TekaTech/expertmind/actions/workflows/validate.yml)

## What the output contains

- the lens, and the mental model it imposes on the question
- two to four observations at that lens's evidence standard
- the constraint that actually binds
- the directions that were filtered, and the test each failed
- a causal mechanism, and how it would be verified
- a recommendation with its cost, what changes if an assumption breaks, and the criteria that belong to the user
- the pattern it reused, or the new one it recorded

## The seven stages

![The seven stages, grouped into three phases](docs/assets/journey.svg)

Three phases, seven stages. Stages 4 and 5 are the part most answers skip and the part that
makes a solution explainable a year later; stage 2 carries most of the value, because naming
the lens decides what counts as evidence, and a wrong premise has to be reframed there.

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

## The examples

| Example | Lens | Question it starts from | What it demonstrates |
|---|---|---|---|
| [Robotics gripper](examples/robotics-gripper.md) | Engineering | How many fingers should a fruit-serving robot have? | A wrong premise; the count is an output of the handling design |
| [Louvre pyramid](examples/louvre-pyramid.md) | Engineering | How does a crowded museum move more visitors through the same building? | Throughput set at the access points, and acceptability as a constraint |
| [SpaceX engine clustering](examples/spacex-engine-clustering.md) | Engineering, finance at the boundary | How do you scale thrust when the chamber size is capped? | Scaling by count, with integration complexity as the stated price |

These are reference examples, not a catalogue. Each one shows the same seven stages doing
their work on a question of a different shape - read them to see how the skill behaves, not
to find your industry in the list.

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
│   ├── PROGRAM.md                  # design note: long-horizon layer (draft)
│   └── assets/journey.svg          # the diagram above
├── frameworks/
│   ├── domains.md                  # seven lenses, evidence standards, micro-cases
│   ├── design-journey.md           # seven stages, with failure signals
│   ├── decision-rules.md           # tests, assumptions, reuse check
│   └── visual-thinking.md          # diagram formats and conventions
├── templates/
│   └── design-journey-template.md  # working sheet
├── knowledge/
│   ├── README.md                   # how the ledger works
│   └── patterns.md                 # reusable mechanisms, with provenance
├── examples/
│   ├── robotics-gripper.md
│   ├── louvre-pyramid.md
│   └── spacex-engine-clustering.md
└── scripts/
    └── validate.py                 # frontmatter, version and link checks
```

`SKILL.md` is deliberately short. Detail lives in `frameworks/` and is read when it is
needed, which keeps the skill cheap to load.

## Experience that accumulates

One answer teaches nothing if the next, similar question is solved from scratch. So each finished
construction writes one entry to [knowledge/patterns.md](knowledge/patterns.md): the shape of the
problem, the constraint that binds it, the mechanism, the price, and where that stops holding -
with the case it came from and the evidence it worked there.

Before constructing, the skill looks for a matching shape. If one fits, it names the entry, says
what differs here, and carries the mechanism over rather than inventing a new one. If none fits,
it constructs and records what it learned. That is how a series of answers becomes knowledge
that deepens with use - each case beginning from what the last one established, rather than from
nothing.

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
