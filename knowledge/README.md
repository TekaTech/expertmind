# The pattern ledger

A solved case is worth more than the answer it produced. If the reasoning behind it stays
inside that one case, the next question of the same shape is solved from scratch - and a
different person, or the same person six months later, will invent a different approach. That
is the failure the ledger exists to prevent.

## What an entry is

An entry records a **mechanism**, not a case. One entry covers every case whose shape matches,
whatever industry it came from.

Each entry carries seven fields:

| Field | What it must hold |
|---|---|
| Shape | The problem recognised in one line, in general terms, recognisable in another industry |
| Binding constraint | What actually limits the options - the one that, if lifted, changes the design |
| Mechanism | The causal chain that makes the answer work, not a list of components |
| Price | What the mechanism costs, and who pays it |
| Where it breaks | The condition under which the mechanism stops holding |
| Provenance | The case it came from, and the evidence that it worked there |
| Transfer | One line on when to reach for it again |

## Rules

1. **Consult before constructing.** Look for the shape first. A familiar problem answered by
   a fresh invention is the exact defect this repository is meant to correct.
2. **Name the entry.** When adapting one, say which entry, and say what differs here. An
   unacknowledged reuse reads as invention; a named reuse can be checked.
3. **Construct when nothing fits, then write the entry.** From the finished journey - mechanism,
   price, breaking condition - never from the intention to write one.
4. **No provenance, no entry.** An entry without a case and without evidence of it working is
   an opinion with a table around it.
5. **A failed transfer is information.** If an entry was reached for and the mechanism did not
   hold, record that in the entry's breaking condition rather than quietly dropping it.
6. **Entries are allowed to be wrong.** Each carries its breaking condition precisely so that
   a later case can retire it.

## How it is used in a reply

Two or three lines, not a section:

> This is the shape in P-03 - irreversible contact damage - but the variability here is wider
> than compliance absorbs, so the mechanism only half applies: keep the compliant interface,
> drop the assumption that the count can stay at three.

If the difference is large enough that the mechanism no longer holds, say so and construct
from scratch. That is a legitimate outcome, and it invalidates the entry.

## Adding to the ledger

Append to [patterns.md](patterns.md) in the same format. Proposals come through
[CONTRIBUTING.md](../CONTRIBUTING.md); the checks are the same as any other contribution:
provenance, one shape per entry, and a breaking condition that is specific enough to test.
