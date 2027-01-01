# The Language Assembly AI skills

A [Repertoire](https://github.com/phillarmonic/repertoire-ai) catalog of AI agent skills for The Language Assembly's tools.

| Skill | Description |
|---|---|
| `lspdev` | Verify LSP servers: inspect, check, scenario-test, snapshot, diff, proxy, replay, fuzz, and bench. |
| `parlando` | Build Go LSP 3.17/3.18 servers with Parlando: handlers, providers, documents and edits. |
| `setup-lspdev` | Install lspdev in GitHub Actions: versions, inputs, outputs and failures. |

Register the catalog once, then install from it:

```shell
repertoire catalog add https://github.com/LanguageAssembly/ai-skills.git --name language-assembly
repertoire add lspdev --catalog language-assembly
```

Every skill declares `metadata.version` in its `SKILL.md` frontmatter. Bump it when the skill's content or behavior changes, so an installed copy can be compared with the catalog.

## lspdev

[lspdev](https://languageassembly.github.io/lspdev/) is a command-line client for
Language Server Protocol servers: inspect capabilities, probe conformance,
run scenario suites, snapshot and diff the interface, proxy an editor session,
replay a recording, fuzz, and benchmark. Install the skill in a repository that
ships or tests an LSP server:

```shell
repertoire add lspdev --catalog language-assembly
```

The skill carries the CLI contract — target selection, JSON and stderr rules,
the exit classes `2/10/20/30/40/50/60/70`, and the conformance rule families —
plus copyable `lspdev.toml` profiles, smoke and autofix suites with golden
files, a SARIF CI workflow backed by the `setup-lspdev` GitHub Action, and
scenario, conformance, and troubleshooting references. It also installs an `AGENTS.md` pointer so an agent reaches for
`lspdev` before hand-rolling a client.

## Parlando

[Parlando](https://languageassembly.github.io/parlando-lsp/) is a Go toolkit for
building LSP 3.17 and 3.18 servers. Install the skill in a Go repository that
implements a language server:

```shell
repertoire add parlando --catalog language-assembly
```

The skill covers the server runtime, typed and raw handlers, commands, the
eight feature provider packages, immutable document snapshots and position
encodings, workspace configuration and atomic edits, protocol profiles, and
verification with Go tests and lspdev. It also installs an `AGENTS.md` pointer
so an agent uses Parlando before hand-rolling JSON-RPC or LSP plumbing.
