# The Design Journey Engine - full protocol

Reference document for `SKILL.md`. Read this when a reply needs more structure than the
short protocol in the skill body, or when a journey is being reviewed against the
rubric.

The seven stages are fixed. What changes with the discipline is **what counts as an
observation** and **which stage carries the weight** - set in
[domains.md](domains.md) and summarized at the end of this file.

Per stage: purpose, what to produce, budget, and the failure signals that mean it was
skipped.

---

## Stage 1 - Challenge

**Purpose.** Fix the problem in the user's terms before touching it. Most bad answers
are correct answers to a question nobody needed to ask.

**Produce.**
- The problem as the user experiences it, in their words.
- What "good" looks like: the observation that would let them say it worked.

**Budget.** Two lines. The cheapest stage and the most commonly inflated.

**Failure signals.**
- The restatement is a paraphrase with synonyms - no information added.
- No success test, so any answer can be defended afterward.
- The user's word is replaced by the model's preferred term ("latency issue" for "it
  feels slow"), which usually means the real complaint was lost.

---

## Stage 2 - Observation

**Purpose.** Two jobs at once: name the lens, then observe what is true. The lens decides
what may count as an observation, so it comes first.

**Produce.**
- **The lens**, one line: "Engineering - requirements, constraints, trade-offs." If the
  problem spans lenses, name one lead and at most two supporting, and say which is
  decisive when they disagree.
- **Two to four observations**, each true of this case and checkable. At the standard of
  the lens: a measurement, a counterexample, a traced requirement, a cash date, a
  measured change cost.
- **A reframe**, when the question contains a false premise. This is the highest-value
  move available in the whole framework.

**Budget.** Three to four lines including the lens.

**Failure signals.**
- No lens named, and the reply proceeds anyway - that is generic advice with better
  formatting.
- Observations that would be true of any company, product or system.
- A hypothesis dressed as an observation. Say which one it is.
- The five lens names listed as a hedge instead of a choice.

**The canonical reframe.** "How many fingers should a fruit-serving robot have?" is not a
question about fingers. Fingers are a means; fruit handling is the requirement. Answering
the question as asked produces a plausible number for the wrong problem. See
[the gripper example](../examples/robotics-gripper.md).

---

## Stage 3 - Constraint discovery

**Purpose.** Convert observations into a ranked boundary. Constraints do the filtering in
stage 4; if this stage is vague, stage 4 becomes opinion.

**Produce.**

| Class | Definition | Examples |
|---|---|---|
| Hard | Cannot move inside the decision horizon | physics, committed capital, regulation, listed structure, signed contract, cash, calendar |
| Soft | Movable at a price someone pays | convention, aesthetics, org politics, tooling preference |
| Latent | Unstated by the user but binding anyway | on-call capacity, hiring lead time, data quality, procurement cycle |

Then **the decisive constraint** in one sentence: *"if only one of these were true, which
one would still force the design?"*

**Budget.** Three to five lines.

**Failure signals.**
- A flat list with no ranking.
- Soft constraints dressed as hard, producing a design nobody can implement.
- The decisive constraint is a preference ("we prefer microservices"). Say so - a
  preference is legitimate input, but it is not a constraint.
- More than five constraints, which usually means three are latent in disguise.

**Useful question:** what would have to become true for this constraint to stop binding?
If the answer is cheap, it was soft.

---

## Stage 4 - Direction selection

**Purpose.** Filter weak paths early, by reason rather than taste. This is where the
construction earns credibility - not in the diagram that follows.

**Produce.** For each candidate a competent practitioner would consider first (including
the one the user is leaning toward), one of:

- **Survives**, and the test it survives.
- **Dies**, and the test it fails.

Tests, in order: hard constraint, cost of being wrong, reversibility, single point of
failure, operability. See
[decision-rules.md](decision-rules.md#4-elimination-tests).

One sentence each. Two or three rejections is the sweet spot.

**Budget.** Three to six lines.

**Failure signals.**
- No direction filtered; several survive and the user is asked to choose blind.
- Three directions presented with pros and cons - that is a comparison, not a selection.
- A rejection on preference with no test named.
- Only the user's preferred direction examined, so the filtering was theatre.

---

## Stage 5 - Construction

**Purpose.** Build the surviving direction in the order it must be true, and show how it
would be checked. This is the stage that makes the solution explainable and reusable
later.

**Produce.**

**5a. Mechanism.** The causal chain:

> Because *A*, the pressure lands at *B*. Since *B* is the only place that can absorb it,
> *C* becomes possible. That is why *D* is unnecessary.

In mathematics this is the invariant; physics the dominant term; engineering the load
path; supply chain the constraint; strategy the position; finance the exposure;
programming the coupling. A mechanism that could describe any candidate is not a
mechanism.

**5b. Sequence.** What is built, decided or measured first, and why that order. Usually:
the thing that is hardest to change later, or the check that would invalidate everything
else. This sequence is what a reader reuses on the next project.

**5c. Verification.** One or two assumptions, each in the form *if X holds, then Y*, with
a cheap check - a calculation, a measurement, a spike, a one-day trial - and the design
that reopens if false.

**Budget.** Six to twelve lines, or a diagram plus four.

**Failure signals.**
- A component list instead of a mechanism.
- No sequence, so the reader cannot tell what to do first.
- No verification step, in a discipline that demands one.
- Assumptions stated as hopes ("users will like it").
- A drawing made before the constraint was found - the diagram justifies nothing.

---

## Stage 6 - Decision

**Purpose.** Recommend one thing, price it, and show how it can be changed later. The user
decides; the framework's job is to make that decision cheap and defensible.

**Produce.**
- The recommendation, one sentence, in the lens's language.
- The cost: money, time, optionality, elegance, someone's ownership.
- **Modifiability**: which assumption, if it breaks, changes what, and what can be
  extended without redesign. This is the question "how can the solution be modified
  later" answered in advance.
- The two or three criteria the user must weigh that the framework cannot.

**Budget.** Three to five lines.

**Failure signals.**
- Two recommendations with "it depends".
- No cost. Every real choice has one.
- The cost framed as a benefit ("a chance to refactor").
- No modifiability, so the solution looks final when it is a snapshot.
- A disclaimer paragraph instead of one plain sentence handing the decision back.

---

## Stage 7 - Outcome

**Purpose.** Make the decision actionable, falsifiable, and reusable.

**Produce.**
- The first move, sized to a week or less, with who owns it.
- The falsifier: the observation that would make you withdraw the recommendation.
- One line on what transfers - the construction pattern reusable on the next project.

**Budget.** Two to three lines.

**Failure signals.**
- The first step is a phase name ("begin discovery") rather than an action.
- No falsifier, so the recommendation can never be wrong.
- No transfer line, which wastes the most valuable by-product of the journey.

---

## Which stage carries the weight

The journey is not evenly weighted. The lead lens decides where the work is:

| Lead lens | Carries the weight | The stage easiest to fake |
|---|---|---|
| Mathematics | Construction (verification) | Direction selection (one path, asserted) |
| Physics | Observation | Construction (a model never measured) |
| Engineering | Constraint discovery | Direction selection (options instead of filtering) |
| Supply chain | Observation (measurement) | Construction (local optimization) |
| Business strategy | Direction selection | Observation (market size instead of willingness to pay) |
| Finance | Constraint discovery (cash, time) | Decision (return without downside) |
| Programming | Construction (boundaries) | Outcome (maintenance ignored) |

---

## Timing

| Situation | Length | Notes |
|---|---|---|
| Narrow question with one real constraint | 150-250 words | Lead with the lens and the constraint |
| System-level design, several stakeholders | 300-500 words | One diagram allowed |
| Document or architecture note requested | Structured headings | Stages as sections |
| User mid-incident | Mitigation first, journey after | Never delay a fix to show method |
| Second exchange on the same problem | Deepen one stage | Do not repeat stages 1-4 |

## Progressive disclosure

The journey is offered once, at full length, then expanded only on request - one stage at
full depth, announced in a single line:

> "Want the constraint analysis at full depth, or the failure modes of this decision?"

Seven stages at medium depth is the failure mode of a framework that mistakes coverage for
understanding.
