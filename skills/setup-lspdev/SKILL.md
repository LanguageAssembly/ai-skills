---
name: setup-lspdev
description: >-
  Install the lspdev CLI in GitHub Actions with the LanguageAssembly/setup-lspdev
  action. Use when a workflow needs lspdev on PATH, when adding an LSP
  conformance job, when pinning or upgrading the lspdev version in CI, when a
  workflow still names phillarmonic/setup-lspdev, or when the action fails with
  a version, download, checksum, or unsupported-platform error. For writing
  suites and running checks, use the lspdev skill.
metadata:
  version: "1.0.0"
---

# setup-lspdev

The action downloads a published lspdev release, verifies it against
`SHA256SUMS`, and adds it to `PATH`. It needs no Go toolchain.

```yaml
- uses: LanguageAssembly/setup-lspdev@v1
  with:
    version: 'v0.3.0'
- run: lspdev check --workspace testdata/project -- ./bin/server --stdio
```

Build the server under test first, with whatever setup it needs.

## Inputs

| Input | Default | Meaning |
| --- | --- | --- |
| `version` | `latest` | An exact tag (`v0.3.0`), a prefix (`v0` or `v0.3`, newest stable match), or `latest` |
| `token` | `${{ github.token }}` | Used for the GitHub API calls that resolve `latest` and prefixes |
| `cache` | `'true'` | Cache the binary between runs |

Pin an exact version in a gate, so a new lspdev release cannot change a passing
build. Exact versions also skip the API call. Keep the leading `v`: `0.3.0` is
not resolved and fails to download.

The action's own tag is separate from the CLI version. `@v1` follows compatible
action releases; it does not pin lspdev.

## Outputs

| Output | Value |
| --- | --- |
| `version` | Installed version without the `v`, such as `0.3.0` |
| `path` | Path of the installed binary |
| `cache-hit` | `true` when the binary came from the cache; empty when `cache` is off |

## Platforms

Linux, macOS, and Windows runners, each on X64 or ARM64. Any other runner fails
with an unsupported operating system or architecture error. A self-hosted
runner needs `bash`, `curl`, and `jq`.

## Move from phillarmonic/setup-lspdev

Change the owner in every `uses:` line to `LanguageAssembly`. Use `@v1` or
`@v1.0.1`. `v1.0.0` looks up releases at lspdev's old address, so `latest` and
prefix versions fail there.

## When it fails

| Message | Cause |
| --- | --- |
| `Failed to fetch latest version` | The API answered without a release; check whether the job pins action `v1.0.0` |
| `Failed to resolve version prefix` | No stable release matches the prefix |
| `Failed to download lspdev` | The tag does not exist, or the `v` is missing |
| `Checksum mismatch` | The archive and `SHA256SUMS` disagree. Report it; never work around it |
| `Installed binary reports X, expected Y` | The release was stamped wrongly, or a cached binary is stale |

A later non-zero exit from `lspdev` itself is a result from the server, not an
install failure. The `lspdev` skill lists the exit classes and has a complete
workflow that uploads SARIF to code scanning.
