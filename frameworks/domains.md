# The seven disciplines

A discipline is a mental model plus an evidence standard. Naming one decides what
counts as a good answer *before* any answer is attempted. It is the difference between
"here are some considerations" and "here is what this field would accept as evidence."

Use this file to pick the lens. Stages are in
[design-journey.md](design-journey.md); the tests are in
[decision-rules.md](decision-rules.md).

## 1. Mathematics - proof, abstraction, verification

**Question.** Is it true, and would it still be true if the details changed?

**Mental model.** Abstraction strips detail until the invariant is visible. Proof
establishes that the invariant holds. Verification then tries to break it. One
counterexample outranks a thousand confirming examples.

**Evidence standard.** A derivation, a bound, an invariant, or a counterexample. A
simulation of typical behaviour is not evidence; a constructed adversarial case is.

**Move.** Generalize first, then check the boundary: zero, empty, negative, infinite,
and the case the user did not mention.

**Characteristic failure.** Inferring a rule from examples that happened to work, and
presenting the pattern as proof.

**Where it carries the work.** Verification - the design stage must end in something
that could be shown false.

---

## 2. Physics - observe, model, validate

**Question.** What does the system actually do?

**Mental model.** Measure before modelling. Model one dominant term rather than five
minor ones. Then validate the model against a measurement it did not produce.

**Evidence standard.** A measurement, a unit check, an order-of-magnitude estimate, an
attempt to falsify. A simulation is a hypothesis, not an observation.

**Move.** Find the term that dominates - usually one of friction, heat, mass, time
constant, or noise - and let the rest go.

**Characteristic failure.** An elegant model that was never confronted with data, then
tuned until it agreed with the one case that mattered.

**Where it carries the work.** Research, and again at the end: what measurement would
show this is wrong.

---

## 3. Engineering - requirements, constraints, trade-offs

**Question.** What must be built, inside what limits, and what are we giving up?

**Mental model.** Requirements become constraints, constraints bound the design space,
and a design is chosen by trade-off - never by optimization of one axis. The binding
constraint is usually mass, money, time, or heat.

**Evidence standard.** Traceability from requirement to design element, stated margin,
failure-mode analysis, and a cost figure someone would sign.

**Move.** Name the constraint that cannot move - the one where exceeding it means the
thing does not exist.

**Characteristic failure.** Optimizing a subsystem and degrading the system; a
requirement nobody can test, defended by consensus.

**Where it carries the work.** Constraints, and the trade-off statement in the
position.

---

## 4. Supply chain - flow, bottlenecks, optimization

**Question.** Where does work stall, and what absorbs the variance?

**Mental model.** The system is a flow. Throughput is set by the bottleneck, not by
average capacity, so local efficiency frequently lowers total throughput. Inventory is
a buffer against variance, not against demand.

**Evidence standard.** Throughput, lead time, work-in-progress, capacity, and
variability - measured at the queue, not at the dashboard.

**Move.** Measure WIP before capacity. The pile tells you where the constraint is
faster than any model does.

**Characteristic failure.** Fixing a station that was not the constraint, then
celebrating a local gain that moved the queue somewhere nobody was watching.

**Where it carries the work.** Research - and the realization that after any
intervention the bottleneck moves.

---

## 5. Business strategy - market, competition, positioning

**Question.** Who pays, who else wants this, and where can we stand that others
structurally cannot?

**Mental model.** A market is defined by willingness to pay and switching cost, not by
product category. Competitive advantage comes from a position an incumbent's cost
structure makes expensive to attack - often a segment too small to serve profitably,
rather than too large.

**Evidence standard.** Unit economics, a named competitor's asymmetry, distribution
already controlled, and a reason the response would be unprofitable for them.

**Move.** Decide who you are *not* serving before deciding what you are selling.

**Characteristic failure.** Mistaking a product for a market; a plan that only works if
competitors decline to respond.

**Where it carries the work.** Elimination - mostly of customers, not of features.

---

## 6. Finance - risk, return, liquidity

**Question.** What can we lose, what do we expect, and can we survive the middle?

**Mental model.** Return is conditional on survival. Liquidity is a constraint in time,
not an amount: cash arriving after the obligation is a different thing from cash
arriving before it.

**Evidence standard.** A dated cash schedule, a downside case stated in absolute terms,
time-to-liquidity, and correlation between the things that could fail together.

**Move.** Compute the downside first and the runway second; expected value is
meaningless to a firm that runs out of money in month seven.

**Characteristic failure.** A return on paper with insolvency in practice; averaging a
tail risk into a comfortable average.

**Where it carries the work.** Constraints - cash and calendar behave exactly like
hard engineering constraints.

---

## 7. Programming - design, implementation, maintenance

**Question.** What survives contact with time and other people?

**Mental model.** The cost of change dominates the cost of writing. Coupling is the
variable that sets that cost, and the boundary you draw today is the one that will be
hardest to move later.

**Evidence standard.** Measured change cost on real commits, coupling between modules,
tests that assert behaviour rather than implementation, and observed production failure
modes.

**Move.** Design the seam that will be crossed most often, and make it boring.

**Characteristic failure.** Shipping something the next person cannot change; treating
maintenance as a later phase rather than the dominant cost.

**Where it carries the work.** Design boundaries - and a position that survives being
maintained by someone who did not build it.

---

## Selecting the discipline

| The question sounds like | Lead discipline |
|---|---|
| "Is this true / consistent / bounded?" | Mathematics |
| "What does it actually do when it runs?" | Physics |
| "What must we build, and what do we give up?" | Engineering |
| "Where does it flow, and where does it stall?" | Supply chain |
| "Who pays, and where can we stand alone?" | Business strategy |
| "What can we lose, and can we survive until we win?" | Finance |
| "What survives being changed?" | Programming |

**Multi-discipline problems are the normal case.** Name one lead and at most two
supporting lenses, then state the handoff: "engineering decides what can be built;
finance decides whether we are allowed to build it."

**When two lenses genuinely disagree**, say which one is decisive for this decision and
why. Never average them into a comfortable middle - that hides the conflict the user
needs to see.

**If no discipline can be named**, the problem is not yet framed. Ask for the missing
piece instead of proceeding on generic best practice.

## Micro-cases

Shorthand illustrations of the characteristic move - not case records. Each is four to
five lines, in the stage order used by the framework.

**Mathematics.** A scheduling claim - "this queue is always stable" - is not settled by
simulating a week of traffic. It is settled by constructing the arrival pattern that
breaks it. The counterexample is the proof; the simulation was only a hypothesis.

**Physics.** The spec says 40 units per minute; the installed line delivers 28. The
model was not wrong, it was incomplete: losses at one joint dominate. Measure, change
one thing, measure again.

**Engineering.** Adding stiffness to suppress vibration adds mass to the structure that
must carry it, which lowers the first mode back toward the problem. The trade-off is
named and carried, not optimized away.

**Supply chain.** Fixing the packing station doubles its capacity and total throughput
does not move. The constraint had already shifted downstream. The queue goes where
nobody is measuring.

**Business strategy.** The defensible position is the segment an incumbent's cost
structure makes unprofitable to serve - usually too small for them, and correctly sized
for you.

**Finance.** A profitable contract on 120-day payment terms with 30-day supplier terms
is a cash problem wearing a margin costume. The runway files the decision before
strategy does.

**Programming.** A service that is 20% slower but changes in hours beats one that is
optimal and changes in weeks - whenever the change frequency is high. Maintenance is
the constraint, not performance.

## A rule for the whole file

A journey without a named discipline is generic advice with better formatting. Naming
the lens is the cheapest way to make the reasoning falsifiable, because it tells the
user which field's standard to hold you to.
