# Example - the fruit-serving robot gripper

**Lens:** Engineering (requirements · constraints · trade-offs), with physics on the contact model.

> Worked teaching example. The question is hypothetical; the numbers are illustrative, not a design record.

## 1. Challenge

"How many fingers should a fruit-serving robot have?" Good means the robot moves fruit from tray to plate at the required rate without bruising it past a threshold a customer would notice.

## 2. Observation

The question is not about fingers. Fingers are a means; fruit handling is the requirement. Answering "three" without saying this produces a plausible number for the wrong problem - and the number then gets defended for reasons nobody can check.

What is true here:

- Fruit varies in size, shape and stiffness, within one order and across the mix.
- Bruising is the failure that matters: it is irreversible, visible to the customer, and happens well below the force that stops the robot.
- Cycle time is set by pick, transfer and place - not by how many contacts the gripper has.
- Every additional finger adds cost, calibration and a cleaning surface.

## 3. Constraint discovery

**Hard:** the fruit-damage threshold; the arm's payload and cycle time; food-contact cleaning rules; existing safety envelope.

**Soft:** the industrial look of the cell; the integrator's preference for proven gripper types.

**Latent:** washdown and residue - not in the brief, and decisive for which materials survive.

**Decisive constraint:** the failure mode is damage to an irregular, compliant object, and it is irreversible. That makes contact pressure and peak force the design variables - and finger count a consequence of them.

## 4. Direction selection

**Rejected - two-finger parallel jaw.** Fast, cheap, well understood. Fails the damage constraint: two flat contacts on an irregular fruit concentrate force where the surface is hardest, and the failure is invisible until the fruit is on the plate.

**Rejected - vacuum cup.** Simple and gentle on flat produce. Fails on irregular surfaces and porous skins, and adds a residue and washdown problem that the latent constraint makes expensive.

**Survives - compliant multi-finger with force sensing.** Distributes load across several contacts, tolerates shape variation, and can be capped below the damage threshold.

## 5. Construction

**Mechanism.** Bruising is governed by peak contact pressure, not by grasp count. Pressure falls when load is spread over more compliant area and when the closing force is capped. So the design problem is *contact area plus force limit*, and the finger count only has to be enough for the grasp to resist rotation under an unknown orientation. Three contacts is the smallest count that does that; a fourth buys stability the task does not need, at the cost of another cleaning surface.

**Sequence.** Measure the damage threshold against force on the softest fruit in the mix first - everything else depends on that number. Then build a two-contact compliant rig and test the grasp. Add the third contact only if rotation, not pressure, turns out to be the failure.

**Verification.** If a compliant three-contact design can hold peak force below the measured threshold across the size range, three fingers are sufficient and sensing is the remaining risk. Check on the instrumented rig with the softest and largest fruit.

## 6. Decision

Start with the three-finger compliant design, and put the next investment into force sensing and closing control rather than into more fingers. **Cost:** three actuated digits, per-finger calibration, a larger cleaning surface, and a control loop that has to be tuned per fruit class. **If the force assumption breaks** - bruising persists at the capped force - the change is in the contact material and the sensing loop, not in the count, so the mechanical design survives. **Criteria for the operator:** fruit mix, cycle time, and how much calibration downtime the line can absorb.

## 7. Outcome

First move: instrument the force and run bruise trials on the actual mix, before committing to the gripper. Falsifier: if peak force cannot be held under the threshold with compliant contacts, move to a soft-bodied gripper and accept slower cycles. **What transfers:** when a question asks for a count, find the failure mode the count is supposed to prevent - the count is an output of that analysis, not an input.
