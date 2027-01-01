---
description: "The decisions the skills catalog is built on: one skill per tool, tested examples and a version in every skill."
---

# ADR 0001: Founding decisions

- **Status:** Accepted
- **Date:** 2027-01-01

## Context

The skills for lspdev and Parlando were part of the `phillarmonic/ai-skills` catalog. When both tools moved to The Language Assembly, their skills moved as well.

## Decisions

| Decision | Reason |
| --- | --- |
| The Language Assembly has its own public catalog | The skills live next to the tools they describe, and anyone can install them without credentials |
| Every tool has exactly one skill, and it changes when the tool's behavior does | A stale skill is worse than none, because an agent follows it with confidence |
| Examples are run against the released tool before they are committed | When the skills moved, running them found three broken suites and a sample server that reported failure after a clean exit |
| Every skill carries `metadata.version` | An installed copy can be compared with the catalog |
| The old catalog keeps a link here and no copies | Two copies drift apart |

## Consequences

- A change to a tool's commands or API isn't finished until its skill is updated.
- Anyone who installed from the old catalog has to [switch once](../install.md#move-from-the-phillarmonic-catalog).
