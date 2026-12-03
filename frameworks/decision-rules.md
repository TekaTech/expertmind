# Decision rules

Reference document for `SKILL.md`. These rules make a journey defensible rather than
merely well written.

A journey is judged twice: once against the evidence standard of the discipline it
named, and once against the rubric at the end of this file.

## 1. Evidence standards

The lens named in the observation stage decides what may count as a finding. Before
writing observations, check the row.

| Domain | Counts as evidence | Does not count |
|---|---|---|
| Mathematics | proof, bound, invariant, constructed counterexample | many examples that agree, simulation of typical cases |
| Physics | measurement, unit check, order-of-magnitude, failed falsification | an untested model, a constant applied to a different regime |
| Engineering | traced requirement, stated margin, failure-mode list, signed cost | a requirement nobody can test, consensus among stakeholders |
| Supply chain | throughput, lead time, WIP, capacity, variability measured at the queue | utilization dashboards, average capacity, local efficiency |
| Business strategy | willingness to pay, competitor asymmetry, unit economics, controlled distribution | total addressable market, customer enthusiasm, analyst reports |
| Finance | dated cash schedule, absolute downside, time-to-liquidity, correlated failures | expected value alone, projections without a cash date |
| Programming | measured change cost, coupling, behaviour-asserting tests, observed production failures | benchmark of a micro-path, style preferences, "clean code" as an argument |

**Rule.** A finding outside the lens's row may still be mentioned - as context, labeled
as such, never as the basis of the decision.

## 2. Constraint taxonomy

| Class | Movable inside the decision horizon? | Cost to move | Role |
|---|---|---|---|
| Hard | No | Prohibitive | Filters directions |
| Soft | Yes | Someone must pay | Shapes the decision, never filters |
| Latent | Yes, but not named by the user | Discovered late, often expensive | Must be tested explicitly |

**Rule.** Only hard constraints may filter a direction. Filtering on a soft constraint is
allowed only when it is named as such: "we are choosing not to spend political capital
here" is legitimate; dressing it as technical is not.

**Rule.** More than five constraints means at least three are soft or latent in disguise.
Collapse them.

## 3. Finding the decisive constraint

Ask in order:

1. Which constraint, if removed, would change the design? If none, there is no decision
   yet - return to observation.
2. Which constraint would a practitioner in this discipline name first? If it differs from
   the user's framing, that gap is usually the insight.
3. Which constraint is cheapest to relax, and who pays? If the answer is "nobody", it was
   not a constraint.

State it in one sentence containing the word *because*.

## 4. Elimination tests

Apply in order; stop at the first test a direction fails.

| Test | Question | Fails when |
|---|---|---|
| Hard constraint | Can it exist inside the binding constraint? | It cannot be built, financed, permitted or staffed |
| Cost of being wrong | If the core assumption is false, how bad and how permanent? | The failure is large and irreversible |
| Reversibility | Does it remove options needed later? | It locks a door that must stay open |
| Single point | Does it concentrate failure where the user cannot absorb it? | One component or person takes everything down |
| Operability | Can the current team run it on a bad Tuesday? | It needs capability the team lacks and cannot hire in time |

Each rejection gets one sentence: direction, test, reason. A rejection without a named
test is an opinion.

**Domain note.** Which test does the work depends on the lens: mathematics filters on
counterexample, physics on failure to measure, strategy on competitor response, finance on
survival through the drawdown, programming on change cost.

## 5. Assumption discipline

- **Maximum two.** More means the analysis is avoiding commitment.
- **Form:** *if X holds, then Y follows.* Both halves falsifiable.
- **Each carries:** a cheap check, an owner, and the design that reopens if false.
- **Never** as a hope ("users will adopt it"). State the behaviour and the threshold.

Bad: "Assuming the team can pick up Kafka quickly."
Good: "If two engineers can run a three-broker cluster after a week of ramp-up, the event
bus removes the write queue; check by standing one up in staging on day three; if not,
fall back to Postgres LISTEN/NOTIFY and accept the 40 ms floor."

## 6. The decision statement

A recommendation, not a verdict. It has five parts and no more:

> **We would** *do X*, **because** *the mechanism*. **It costs** *Y*. **If** *assumption*
> **breaks, we change** *Z*. **The decision is** *yours*, **on** *[criteria]*.

**Rule.** No recommendation without a cost. No recommendation without a falsifier. No
recommendation without saying how it is modified later - "modifiability" is the question
users ask most often and frameworks answer least often.

**Rule.** Hand the decision back once, plainly. A second paragraph of disclaimers is a way
of not having recommended anything.

## 7. When two disciplines disagree

Common and legitimate: engineering says it can be built, finance says it cannot be
afforded; strategy says the segment is right, supply chain says it cannot be served.

Resolve in this order:

1. **Name the conflict** in one sentence. Hiding it is the failure.
2. **Say which lens is decisive for this decision**, and why: "cash decides here, because
   the program does not survive to the point where the engineering advantage pays."
3. **Do not average.** A midpoint between "unaffordable" and "buildable" is a number
   nobody can defend.

## 8. Quality rubric

Score each criterion 0, 1, or 2. Total out of 10.

| # | Criterion | 0 | 1 | 2 |
|---|---|---|---|---|
| 1 | Observation and lens | No lens; question restated | Lens named; observations true but unsurprising | Lens named, and an observation reframes the problem or measures something real |
| 2 | Decisive constraint | Absent or generic | Named, weakly supported | Named, ranked against alternatives, and it is the binding one |
| 3 | Direction selection | Nothing filtered | Filtered on preference | Filtered on an identified test, reason stated |
| 4 | Construction and verification | Component list, no test | Mechanism described, unverified | Causal chain, plus the lens's own check that could falsify it |
| 5 | Decision and modifiability | Verdict, no cost | Cost stated, no criteria | Cost, modifiability and criteria stated; decision returned to the user |

**Interpretation.**
- 9-10: an answer a competent practitioner can follow, argue with, and defend.
- 7-8: usable; usually one weak stage.
- 5-6: a competent summary; the user learns the considerations, not the construction.
- 0-4: an answer, not a journey.

**Weighting note.** Criterion 1 and 4 carry most of the framework's value. A journey with
good observations and no construction is a briefing; good construction with no observation
is a guess with detail.

## 9. Worked scoring example

Claim under review:

> "Use read replicas to scale the checkout service. Reads are 90% of traffic, so replicas
> will take the load off the primary."

| # | Score | Reason |
|---|---|---|
| 1 | 0 | No lens named; "scaling" is a topic, not a discipline |
| 2 | 1 | Read share named, but the binding constraint is write serialization; never identified |
| 3 | 0 | Nothing filtered - replicas are asserted |
| 4 | 0 | No mechanism, no verification; "takes the load off" is not causal |
| 5 | 0 | No cost, no modifiability: replica lag, failover complexity, three more things to operate |
| **Total** | **1/10** | An answer, not a journey |

The corrected version names programming and engineering as the lenses, observes that
writes queue behind one primary, filters read replicas because they do not touch the
queue, constructs where writes can batch or partition, states the cost it accepts -
bounded staleness or a partitioned key space - and says what would overturn it.

## 10. When to abandon the journey

Stop and answer directly when any of these holds:

- The question is factual and the answer fits in a sentence.
- The user is mid-incident and needs a mitigation now.
- The user has already decided and wants execution.
- The user has asked for "just the answer" once, and again after the first journey.
- Two exchanges have passed without convergence - the problem is under-specified, so ask
  for the missing input instead of continuing.
- No lens can be named. Then ask what decision is actually being made, rather than running
  a generic journey.

Continuing past these signals is the failure mode the framework exists to avoid.
