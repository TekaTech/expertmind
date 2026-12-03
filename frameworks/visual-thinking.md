# Visual thinking

Reference for `SKILL.md`. ExpertMind encourages visual problem exploration whenever the
problem has structure. Complex problems are often easier to understand when they can be
seen rather than described.

## The rule

**Draw first, explain second.** A diagram carries the structure; two or three lines
beneath it carry the consequence. Text that describes a shape the reader has to assemble
in their head is the most expensive way to spend the reader's attention.

One diagram per journey. It earns its place only if it says something the prose cannot
say as briefly.

## Formats and when each is right

| Format | Use when | The reader's question it answers |
|---|---|---|
| Sketch | Early ideation, proportions, physical arrangement | "What would this look like?" |
| System map | Components, dependencies, ownership, boundaries | "What talks to what?" |
| Decision tree | Branching choices with criteria at each node | "Where does this split, and on what?" |
| Process flow | Sequence, handoffs, queues, waits | "What happens in what order, and where does it wait?" |
| Architecture layout | Spatial or structural arrangement, load paths, zones | "How is it laid out, and what carries what?" |
| Whiteboard diagram | Explaining the decision to a third party | "How do I draw this for my team?" |

The last one is the one people actually reuse. If a journey must be explainable to
someone else (question 5 in the skill), a whiteboard-grade diagram is often the deliverable
that survives the meeting.

## Conventions

- **Mermaid** for flows, sequences and state: `flowchart`, `sequenceDiagram`,
  `stateDiagram-v2`.
- **ASCII** for small taxonomies, layouts and stacks, inside a fenced block, under 80
  columns.
- **Tables** when the content is genuinely tabular. A table pretending to be a diagram is
  worse than either.
- **Labels in the user's vocabulary**, not the model's. If they say "packing", the box
  says "packing", not "order consolidation node".
- **Every diagram gets one line of prose** stating what it means for the decision. A
  diagram with no consequence is decoration.
- No generated imagery, no decorative iconography, no gradients. The diagram is an
  argument, not a slide.

## Sizing

- Nodes: 3-9. Past nine, split into two diagrams or promote the detail into prose.
- Depth: 3 levels. Past three, the reader is reading code.
- One concept per diagram. If it needs a legend, it needs splitting.

## Failure modes

1. **Diagram as decoration** - it repeats the paragraph above it.
2. **Too dense** - every component drawn, none prioritised. This hides the constraint.
3. **No boundary** - external systems and internal ones in the same visual language.
4. **Stale diagram** - the text was revised and the picture was not, so the reader trusts
   the wrong one.
5. **Picture instead of thinking** - the diagram was drawn to look thorough before the
   constraint was found. Find the constraint first, then draw.

## Example - one diagram, one consequence

```mermaid
flowchart LR
    A[Ingest] --> B[Validate]
    B --> C[Queue]
    C --> D[Pack]
    D --> E[Load]
```

If the queue sits at `Pack`, adding capacity at `Validate` buys nothing. The diagram's
only job here is to show where the inventory accumulates - that is the constraint, and
the flow makes it visible in one glance.
