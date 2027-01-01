---
description: "Agent skills that teach a coding agent to test and build language servers with lspdev, Parlando and setup-lspdev."
---

# Agent skills for building and testing language servers

These skills teach a coding agent how The Language Assembly's tools behave, so it runs the right command, reads the exit code correctly and doesn't invent an API. They install into Claude Code, Codex, Cursor, Copilot and other agents with [Repertoire](https://phillarmonic.github.io/repertoire-ai/).

Using a coding agent? Paste this and it does the setup:

```text
Read https://languageassembly.github.io/ai-skills/llms.txt and install what I need.
```

Doing it yourself? Register the catalog once, then add a skill:

```bash
repertoire catalog add https://github.com/LanguageAssembly/ai-skills.git --name language-assembly
repertoire add lspdev --catalog language-assembly
```

## Pick a skill

| Your project | Skill |
| --- | --- |
| Has a language server to test | [`lspdev`](skills.md#the-lspdev-skill) |
| Builds a language server in Go | [`parlando`](skills.md#the-parlando-skill) |
| Tests a language server in GitHub Actions | [`setup-lspdev`](skills.md#the-setup-lspdev-skill) |

## How it reaches your agent

```mermaid
flowchart LR
  T[A tool changes] --> S[Its skill is updated here]
  S --> C[Commit to the catalog]
  C --> R[repertoire add or update]
  R --> A[Installed for each of your agents]
```

## What the skills do not do

A skill is guidance, not software. It doesn't install the tool it describes, and an agent can still get things wrong. Installed copies stay as they are until you run `repertoire update`.

## Read next

- [Install the skills](install.md) for one repository or for your whole machine.
- [Skills](skills.md): what each one covers.
- [Maintain a skill](maintain.md) when a tool changes.
