# Patterns

One entry per mechanism. Format and rules: [README.md](README.md).

Entries are seeded from the worked cases in [examples/](../examples/). They are what the skill
reaches for first when a new question has the same shape.

---

## P-01 · Scale by count when the unit is capped

**Shape.** One unit's capability has a hard ceiling - chamber volume, die size, tool envelope,
single-machine throughput - and demand keeps growing past it.

**Binding constraint.** The ceiling is physical, contractual or developmental, not economic.
Lifting it means starting a new program, with its own schedule and its own failure risk.

**Mechanism.** Replicate a unit that is already qualified. Capability then scales with count,
and the hard problem moves from *making a bigger unit work* to *making many units work
together* - feed, structure, control, coordination. The engineering you cannot avoid becomes
integration, which is cheaper to test on the ground than a new combustion chamber is to develop.

**Price.** Plumbings and manifolds multiply; failure points multiply; structural and acoustic
loads become a design problem of their own; the architecture looks wrong to reviewers until it
flies.

**Where it breaks.** When coordination cost grows faster than count - control authority,
synchronisation, shared feed - or when the system is mass-critical and integration mass cancels
the gain.

**Provenance.** [SpaceX engine clustering](../examples/spacex-engine-clustering.md). Evidence:
nine engines on one vehicle, engine-out compensation demonstrated on test stands before flight.

**Transfer.** Reach for it when the unit already works, the ceiling is immovable, and schedule
does not allow developing a larger unit.

---

## P-02 · Throughput set at the boundary, not inside

**Shape.** A service moves slower than its interior capacity because everything enters and
leaves through too few points.

**Binding constraint.** The number and position of access points. Interior capacity sits idle
while queues form at the doors.

**Mechanism.** Add capacity where the demand arrives, and keep each access point doing one
thing, so it can be simple. Distribution is the design; reversibility comes from the fact that
an added point is a point, not a system.

**Price.** The new interface is visible. It has to be acceptable - to heritage review, to
planning, to the brand, to the people who look at it every day - so the cost is not only
construction but justification. Screening, staffing and wayfinding all get redistributed.

**Where it breaks.** When the added access point damages the thing being served, or when the
perimeter itself is capped by a rule that cannot be argued with.

**Provenance.** [Louvre pyramid](../examples/louvre-pyramid.md). Evidence: dispersed entrances
were the rejected alternative; transparency and daylight were the acceptability tests that
decided the form.

**Transfer.** Before optimising the interior, count the doors - and check what the door will
look like from outside.

---

## P-03 · Irreversible damage at the interface

**Shape.** Something is handled, processed or touched whose failure cannot be undone: fruit,
wafers, tissue, reputation, trust.

**Binding constraint.** A peak force or contact pressure below which damage does not occur. It
is a threshold, not a preference.

**Mechanism.** Make the interface compliant so force distributes and adapts to irregular shape.
The number of contacts then becomes an output of the design rather than an input to it, and the
next increment of capability goes into sensing - where the damage actually happens - instead of
into more actuators.

**Price.** Slower cycles, calibration per item class, a sensing stack to maintain, and a
control problem that is harder than a rigid gripper's.

**Where it breaks.** When the size or variability range is wider than compliance can absorb, or
when cycle time dominates and gentleness must be traded away.

**Provenance.** [Robotics gripper](../examples/robotics-gripper.md). Evidence: peak force
measured on the softest and largest fruit in the range, on an instrumented rig.

**Transfer.** When damage is irreversible, design the interface to be gentle first, and add
strength later.
