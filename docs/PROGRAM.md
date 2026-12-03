# The long-horizon layer

Design note for v1.1. Status: draft.

The current skill answers one question well in one session. Professional work is not one
question. It is a program: several task lines running in parallel, decisions that outlive
the conversation, assumptions that quietly expire, and context that decays between
sessions. This note defines the layer that makes ExpertMind useful over months rather
than hours.

## What actually breaks over time

1. **Memory.** What was decided, on which evidence, and what would reverse it, does not
   survive the chat window. The next session re-litigates settled questions, or worse,
   silently contradicts them.
2. **Concurrency.** Three lines compete for attention and share constraints. Without a
   policy, the loudest line advances and the binding one waits - which is exactly the
   supply-chain failure the framework already describes, applied to the work itself.
3. **Decay.** A decision that was right in March is a liability in September unless the
   assumption behind it is re-tested. Nobody re-tests what nobody recorded.

A single skill cannot fix any of these by reasoning alone, because it has no state. The
fix is to move state out of the conversation and into files, and to make reading them the
first act of every session.

**Honest constraint.** A skill is text; it cannot run on a schedule or in the background.
"Long-term support" therefore means *persistent artifacts plus a review ritual the user
actually triggers* - not an autonomous agent. Anyone promising more is describing a
service, and this project is not one.

## The artifacts

Four files in a `.expertmind/` directory at the root of the project they belong to.

| File | Purpose | Cap |
|---|---|---|
| `program.md` | Charter: scope, success tests, non-goals, constraints register with owners, stakeholders | 1 page |
| `lines/<slug>.md` | One task line: lens, current stage, binding constraint, open decisions, blocked-by, next move, falsifier | 1 page each |
| `decisions.md` | Append-only register: date, decision, lens, evidence at the time, cost, falsifier, review date, status | 1 line per decision |
| `assumptions.md` | Assumption, check, owner, expiry, current status | 1 line per assumption |

Why files and not conversation: a skill cannot remember, but it can read. Every session
opens by reading these four, never by assuming it knows the project.

## The cadence

- **Open (two minutes).** Read `program.md` and the one line in play. Restate the
  situation in one sentence. Name the single thing this session advances.
- **Work.** Run the seven-stage engine on that line only, at that line's granularity.
- **Close (two minutes).** Update the line's stage, append any decision or assumption with
  its review date, set the next move and its owner.
- **Review (weekly or fortnightly).** Three outputs only: constraints re-ranked,
  assumptions given a verdict, lines moved (promote, park, kill).

If closing takes more than three minutes, the artifacts are too heavy and the practice
will be abandoned - the same failure as a maintenance process that costs more than the
maintenance.

## Attention policy

Thrash, not lack of ideas, is the dominant failure of long projects.

- One line advances per session. The others get a status line, not a journey.
- A new line requires a named owner, a success test, and a first move - otherwise it is
  an idea, not a line.
- A line with no progress across two reviews is parked or killed explicitly. Silent
  abandonment is the thing that makes programs feel like failures three months later.

## What the layer adds to the engine

Two stages the single-session engine does not have:

- **Portfolio review, before Challenge.** Which line is binding now, which is waiting on
  someone else, which is dead but unburied. Without this, the session begins with
  whatever the user last thought about.
- **Harvest, after Outcome.** Update the registers, and note what transfers to the other
  lines. The by-product of one line is usually an input to another.

The seven stages do not change. The layer decides *which* line runs them.

## Decay rules

- Every decision carries a review date. An expired decision is re-opened, not re-cited.
- Evidence has a half-life. Prices, throughput, market share and team capacity older than
  one review cycle are treated as assumptions, not findings.
- A constraint not re-tested in two reviews is tagged `unverified`, and the tag appears
  wherever it is used.
- When the conversation conflicts with the register, the register wins until it is
  explicitly revised - and the revision is recorded with the reason.

## Failure modes

1. **Register rot.** Written once, never read. Fix: the open step reads it aloud, in one
   line.
2. **Ceremony.** Review becomes status theatre. Fix: exactly three outputs, listed above.
3. **File bloat.** A line grows into a project plan. Fix: one page; overflow becomes a
   decision entry.
4. **False memory.** The skill claims continuity it does not have. Fix: never state a
   fact absent from the files or the current turn.
5. **Premature program.** Applying this layer to a two-day task. Threshold: use it only
   when at least two lines or three sessions are expected.

## What the layer must never do

- Invent history that is not in the files.
- Present a proposed decision as a made one.
- Let an expired assumption drive a decision without an explicit re-validation note.
- Reopen a settled decision without recording why.

## Packaging decision

Recommended: a **second skill file**, `program/SKILL.md`, installed as
`expertmind-program`, in the same repository, sharing `frameworks/`.

Reasons: a host loads one `SKILL.md` per skill, and the long-horizon protocol is long
enough that folding it into the core skill would triple the context cost of every ordinary
question. Two skills, one repository: the journey stays cheap, the program layer is
loaded only when a program is actually being run.

Open questions still to settle:

- Naming. Descriptive is safer than a new trademark: "ExpertMind Program layer".
- Location of `.expertmind/` when the project is not a code repository.
- Degraded mode: hosts that cannot write files need a single-session ledger the user can
  copy out, otherwise the layer is unusable on chat-only surfaces.

## Acceptance tests

- After three sessions, a colleague who was not present reconstructs the program in under
  ten minutes from the files alone.
- Every active line has a next move, an owner, and a falsifier.
- No assumption past its review date is used without an explicit re-validation note.
- Opening a session costs under two minutes and one screen.
