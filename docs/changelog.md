---
description: "Changes to The Language Assembly's agent skills catalog."
---

# Changelog

Each skill has its own version. The catalog has no releases: an install takes the current commit of `master`, or the commit a lockfile records.

## 2027-01-01

### Added

- This documentation site, with a glossary, and an `llms.txt` that a coding agent can follow to install the skills.
- `setup-lspdev` 1.0.0, a new skill.

### Changed

- `lspdev` 1.2.0 and `parlando` 1.1.0 moved here from `phillarmonic/ai-skills`. Their links and module paths now name The Language Assembly.

### Fixed

- `parlando`: the minimal server exited with status 1 after a clean shutdown.
- `lspdev`: three of the four bundled suites failed when they were run as shipped.
- `lspdev`: the skill said every server command takes the same flags. `test`, `proxy` and `replay` differ.
