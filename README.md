<div align="center">

# ExpertMind™

### See How Solutions Are Constructed

*ExpertMind is a professional solution-construction framework designed to work alongside AI.*

![version](https://img.shields.io/badge/version-0.9_beta-blue)
![license](https://img.shields.io/badge/license-MIT-green)
![PRs](https://img.shields.io/badge/PRs-welcome-brightgreen)
[![validate](https://github.com/TekaTech/expertmind/actions/workflows/validate.yml/badge.svg)](https://github.com/TekaTech/expertmind/actions/workflows/validate.yml)

</div>

---

Most AI systems focus on delivering answers. ExpertMind focuses on preserving the path that leads to those answers.

Rather than generating conclusions immediately, ExpertMind helps users understand how experts observe problems, identify constraints, eliminate weak directions, evaluate alternatives, and progressively construct practical solutions.

**The goal is simple: help people see how great solutions are built, not just what the final answer is.**

## Contents

- [Why ExpertMind](#why-expertmind)
- [What makes it different](#what-makes-it-different)
- [Core disciplines](#core-disciplines)
- [The Design Journey Engine](#the-design-journey-engine)
- [A worked example](#a-worked-example)
- [Visual thinking](#visual-thinking)
- [Guiding principles](#guiding-principles)
- [Install](#install)
- [Usage](#usage)
- [Examples](#examples-how-a-question-is-handled)
- [Repository layout](#repository-layout)
- [Quality bar](#quality-bar)
- [Knowledge sharing](#knowledge-sharing)
- [Status](#status)
- [License](#license)

## Why ExpertMind

AI can generate answers. But many professionals still struggle with:

| Question | What ExpertMind provides |
|---|---|
| How was this solution developed? | The construction path, stage by stage |
| Which assumptions were made? | At most two, each labeled and falsifiable |
| What alternatives were considered? | The directions that were filtered, and the test each failed |
| How can the solution be modified later? | What changes if an assumption breaks; what extends without redesign |
| How do I explain the decision to others? | The path itself *is* the explanation - it survives the meeting |
| How can the approach be reused? | The construction pattern that transfers to the next project |

ExpertMind addresses these by making the construction process visible, while keeping users in control of the final decision.

## What makes it different

| Traditional AI | ExpertMind |
|---|---|
| Problem → **Answer** | Challenge → Observation → Constraints → Design Evolution → Decision → Outcome |

The objective is not to expose AI reasoning. The objective is to help humans build stronger solutions.

A traditional answer is correct or not, and the user can only accept or ignore it. A constructed solution can be disagreed with at a specific point - the observation, the constraint, the rejected direction, the assumption - which is the mechanism by which expert guidance actually gets used rather than filed.

## Core disciplines

ExpertMind supports professional thinking approaches from seven major disciplines. Each is a mental model plus an evidence standard, and the one you name decides what counts as an observation.

| Domain | Mental model |
|---|---|
| **Mathematics** | Proof · Abstraction · Verification |
| **Physics** | Observe · Model · Validate |
| **Engineering** | Requirements · Constraints · Trade-offs |
| **Supply Chain** | Flow · Bottlenecks · Optimization |
| **Business Strategy** | Market · Competition · Positioning |
| **Finance** | Risk · Return · Liquidity |
| **Programming** | Design · Implementation · Maintenance |

These disciplines form the foundation of the ExpertMind framework. Full treatment - core question, evidence standard, characteristic failure, and where each lens concentrates the work - is in [frameworks/domains.md](frameworks/domains.md).

Real problems span several lenses. The framework asks for one lead and at most two supporting, plus a statement of which one is decisive when they disagree. It never averages them.

## The Design Journey Engine

```mermaid
flowchart TD
    A["1 · Challenge<br/><small>what the user faces</small>"] --> B["2 · Observation<br/><small>lens + what is true</small>"]
    B --> C["3 · Constraint Discovery<br/><small>hard, soft, latent, decisive</small>"]
    C --> D["4 · Direction Selection<br/><small>filter weak paths</small>"]
    D --> E["5 · Construction<br/><small>mechanism, sequence, verification</small>"]
    E --> F["6 · Decision<br/><small>recommendation, cost, modifiability</small>"]
    F --> G["7 · Outcome<br/><small>first move, falsifier, transfer</small>"]
```

Stages 4 and 5 are the "design evolution" - the part most systems skip and the part that makes a solution explainable a year later. Stage 2 is where the framework earns most of its value: naming the lens, and reframing the question when its premise is wrong.

Unlike traditional explanation systems, ExpertMind helps users explore and build solutions rather than simply reviewing completed answers.

## A worked example

**Question.** How many fingers should a fruit-serving robot have?

**Traditional AI.** "Use three fingers."

**ExpertMind.**

- **Observation.** The robot is not handling fingers. It is handling fruit. The count is an output of the design, not an input - and answering the number directly produces a plausible value for the wrong problem.
- **Constraint.** Fruit is soft, irregular and easily damaged, and the damage is irreversible. That makes contact pressure and peak force the design variables.
- **Construction.** Focus first on fruit handling, then determine gripper requirements. Three contacts is the smallest count that resists rotation under an unknown orientation; a fourth buys stability the task does not need.
- **Decision.** Start with a three-contact compliant design, and invest in sensing and closing control before adding fingers.

The answer becomes easier to understand, modify, and extend. The full seven-stage version is in [examples/robotics-gripper.md](examples/robotics-gripper.md).

## Visual thinking

ExpertMind encourages visual problem exploration whenever possible. Complex problems are often easier to understand when they can be seen rather than described.

Supported formats: **sketches**, **system maps**, **decision trees**, **process flows**, **architecture layouts**, and **whiteboard diagrams**.

The rule is *draw first, explain second* - one diagram per journey, and two or three lines beneath it carrying the consequence. Format selection and conventions are in [frameworks/visual-thinking.md](frameworks/visual-thinking.md).

## Guiding principles

1. **Observe before solve.** Understanding the problem is often more valuable than rushing to a solution.
2. **Construct before conclude.** Solutions emerge through structure, constraints and decisions.
3. **Visualize before explaining.** When possible, draw first and explain second.
4. **Filter weak paths.** Reduce noise by removing low-value directions early.
5. **Use practical assumptions.** Avoid unnecessary complexity and endless analysis.
6. **Progressive disclosure.** Keep discussions concise and expand only when deeper exploration is requested.

These are operational, not decorative: the skill body enforces a budget per stage, a maximum of two assumptions, and a hard limit on one diagram.

## Install

The skill is a folder containing `SKILL.md` at its root. Name the folder `expertmind` so it matches the `name` field in the frontmatter.

### Claude Code

Personal (available in every project):

```bash
git clone https://github.com/TekaTech/expertmind.git ~/.claude/skills/expertmind
```

Project-scoped (shared with the team, committed to their repo):

```bash
mkdir -p .claude/skills
git clone https://github.com/TekaTech/expertmind.git .claude/skills/expertmind
```

If you downloaded the folder as `ExpertMind_v1`, place it under the skills directory as `expertmind` - the directory name is part of the contract.

### Claude.ai and desktop apps

1. Download the repository as a ZIP.
2. Confirm `SKILL.md` sits at the archive root, not one level down inside `ExpertMind_v1/`.
3. Upload it under **Settings → Capabilities → Skills**.

### Other agent hosts

Any host that reads `SKILL.md` with YAML frontmatter (`name` + `description`) can run it unchanged. There are no tool calls, no scripts and no dependencies in the skill body, so it works in hosts without a code-execution sandbox.

### Verify

Ask the agent: *"Do you have a skill called expertmind?"* Then ask a design question rather than a lookup. A working install names a lens, and filters at least one direction, within the first exchange.

## Usage

Give it a problem with stakes and constraints. The sharper the constraints in your prompt, the sharper the construction.

**Does not fire on:**

> "What's the flag to make rsync preserve hard links?"

> "Summarize this contract."

**Fires on:**

> *Engineering.* "Our checkout service holds 400 rps at peak and the database is the bottleneck. Replicas make reads cheaper but the writes still queue behind one primary. Two engineers, six weeks. What do we do?"

> *Business strategy.* "We're a two-person team entering a market dominated by an incumbent with 200 salespeople. Which segment can we actually hold?"

> *Finance.* "This contract is profitable on paper but pays in 120 days while our suppliers want 30. Do we take it?"

Each reply runs the same seven stages and produces a different construction, because the lens changed what counted as an observation.

## Examples: how a question is handled

An example here is not a showcase of a famous solution. It is a **worked answer to a question** - the seven stages applied to something concrete, so you can see how the framework handles a real prompt: what it notices, what it treats as the constraint, what it refuses to keep, and what it charges for the answer.

Read one to calibrate your expectations before you run the skill on your own work. The teaching value is in the handling, not in the subject matter.

| Example | Lens | Status |
|---|---|---|
| [Fruit-serving robot gripper](examples/robotics-gripper.md) | Engineering | Available |
| [Louvre Pyramid](examples/louvre-pyramid.md) | Engineering / architecture | Available |
| [SpaceX engine clustering](examples/spacex-engine-clustering.md) | Engineering | Available |
| Apollo mission architecture | Engineering | Planned |
| Dyson cyclonic vacuum | Product and design | Planned |
| Apple product simplification | Product and design | Planned |
| Toyota Production System | Operations | Planned |
| Amazon fulfillment architecture | Operations | Planned |
| Network flow optimization | Operations | Planned |

Three examples ship today. The rest are scheduled in [ROADMAP.md](ROADMAP.md); the repository does not advertise content it does not ship. A four-line micro-case for each of the seven disciplines is in [frameworks/domains.md](frameworks/domains.md), so every lens is at least demonstrated at sketch level.

## Repository layout

```
expertmind/
├── SKILL.md                          # the skill - frontmatter + Design Journey Engine
├── README.md                         # this file
├── CHANGELOG.md                      # Keep a Changelog, SemVer
├── LICENSE                           # MIT
├── NOTICE.md                         # trademark, responsibility, data handling
├── CITATION.cff                      # machine-readable citation
├── CONTRIBUTING.md                   # how to propose an example
├── ROADMAP.md                        # what ships next
├── SECURITY.md                       # reporting and scope
├── .gitattributes                    # LF normalization
├── .gitignore
├── .github/workflows/validate.yml    # frontmatter + link check on every push
├── docs/
│   └── VISION.md                     # why the path matters
├── frameworks/
│   ├── domains.md                    # seven lenses, evidence standards, micro-cases
│   ├── design-journey.md             # seven stages in full, with failure signals
│   ├── visual-thinking.md            # diagram formats and conventions
│   └── decision-rules.md             # tests, assumptions, rubric
├── templates/
│   └── design-journey-template.md    # working sheet with the lens field
├── examples/
│   ├── robotics-gripper.md
│   ├── louvre-pyramid.md
│   └── spacex-engine-clustering.md
└── scripts/
    └── validate.py                   # dependency-free repo checks
```

`SKILL.md` stays short on purpose. The lenses and stage detail live in `frameworks/` and are pulled in when they are needed - which keeps the skill cheap to load and easy to audit.

## Quality bar

A journey is scored out of 10 across five criteria, two points each. Full rubric, with scoring notes and a worked example, is in [frameworks/decision-rules.md](frameworks/decision-rules.md).

1. **Observation and lens** - the lens is named, and an observation reframes or measures something real.
2. **Decisive constraint** - the binding one, not the convenient one.
3. **Direction selection** - a weak path is filtered on a named test.
4. **Construction and verification** - a causal mechanism plus the lens's own falsifier.
5. **Decision and modifiability** - cost, what changes if the assumption breaks, criteria handed back.

Anything below 7 is a summary, not a construction.

## Knowledge sharing

ExpertMind is a knowledge-sharing framework. The project does not claim ownership of the disciplines, theories or public knowledge that inspired its thinking models.

Its purpose is to make professional problem-solving approaches more accessible and easier to apply across research, engineering, design, software, strategy and innovation. That is why the repository is MIT-licensed: use it, adapt it, teach with it, ship it inside commercial work, provided the copyright notice is kept.

ExpertMind assists human decision-makers. Users remain responsible for engineering validation, regulatory compliance, financial decisions, legal interpretation, safety reviews and production deployment. It is a professional support framework, not a substitute for certified expertise. See [NOTICE.md](NOTICE.md).

## Status

| | |
|---|---|
| **Release** | ExpertMind v0.9 Beta |
| **Category** | Professional Solution Construction Framework |
| **Focus** | Design, Engineering, Research Framing, Architecture and Innovation |
| **License** | MIT |

> Most AI delivers conclusions. ExpertMind preserves the path that leads to them.

## License

MIT. Terms in [LICENSE](LICENSE). "ExpertMind" and "Design Journey Engine" are trademarks of Jack Qiu; the word marks are not licensed for use in the name of a derived product, though the content itself may be reused freely.

If you cite this work:

> Qiu, J. (2026). *ExpertMind* (v0.9.0-beta) [Computer software].

Machine-readable metadata: [CITATION.cff](CITATION.cff).
