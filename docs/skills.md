---
description: "What the lspdev, parlando and setup-lspdev agent skills cover, and when an agent loads each one."
---

# Skills

| Skill | Version | Tool |
| --- | --- | --- |
| `lspdev` | 1.2.0 | [lspdev](https://languageassembly.github.io/lspdev/) |
| `parlando` | 1.1.0 | [Parlando](https://languageassembly.github.io/parlando-lsp/) |
| `setup-lspdev` | 1.0.0 | [setup-lspdev](https://languageassembly.github.io/setup-lspdev/) |

Each skill also adds a short section to the project's `AGENTS.md`, which tells an agent when to load it.

## The lspdev skill

For a repository that ships or tests a language server. It covers:

- Choosing the server to test, over stdio, TCP or a listening port.
- Reading the JSON output and branching on exit codes.
- The edit, build and check loop, and the scenario suite format.
- Locking the public interface with snapshots.
- The conformance rule families, SARIF output and troubleshooting.

It includes files to copy: `lspdev.toml` profiles, four scenario suites with golden files, and a GitHub Actions workflow.

## The parlando skill

For a Go repository that builds a language server with Parlando. It covers:

- A minimal server, and how to grow it.
- The eight feature provider packages.
- Document snapshots, position encodings and workspace edits.
- LSP 3.17 and 3.18 protocol profiles.
- Verifying the server with Go tests and lspdev, and the common mistakes.

## The setup-lspdev skill

For a GitHub Actions workflow that needs lspdev. It covers the action's inputs and outputs, version pinning, supported runners, the move from `phillarmonic/setup-lspdev`, and the cause of each error message.
