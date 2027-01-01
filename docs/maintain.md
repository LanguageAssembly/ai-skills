---
description: "Add or update a skill in the catalog, test its examples against the released tool, and bump its version."
---

# Maintain a skill

Every tool of The Language Assembly has a skill here. When a tool's commands, flags, output, exit codes or public API change, its skill changes too.

## Update a skill

1. Read the tool's changelog since the skill last changed.
2. Edit `skills/<name>/SKILL.md` and its reference files.
3. Run every command, suite and code sample you touched against the released tool. An example that was never run is the most common way a skill goes wrong.
4. Raise `metadata.version` in `SKILL.md`: the patch number for a correction, the minor number for new guidance.
5. Update the version in the [skills table](skills.md) and add a line to the [changelog](changelog.md).
6. Run `xdrun ci`.

`xdrun ci` fails when the catalog, the skill versions and these pages disagree.

## Try it before you push

Repertoire reads committed content, so commit first. Then install from your checkout, in a scratch repository:

```bash
repertoire --project --override language-assembly=/path/to/ai-skills add lspdev --catalog language-assembly
```

## Add a skill

1. Create `skills/<name>/SKILL.md` with a `name`, a `description` and a `metadata.version`. The description decides when an agent loads the skill, so name the tasks and the terms a person would use.
2. Create `skills/<name>/pointers/agents.md`, a few lines for the project's `AGENTS.md`.
3. Add the skill to `repertoire.yaml`, to the [skills page](skills.md) and to the README.

## Write for an agent

- Put the command before the explanation.
- Say what to do for each outcome, including an outcome that decides nothing.
- Name the mistakes agents make with the tool, and the correct step.
- Leave out how the tool is built. A skill is for using it.
