<div align="center">
  <img src="docs/assets/phillarmonic-symbol.png" alt="The Language Assembly AI skills" width="120">
  <h1>The Language Assembly AI skills</h1>
  <p><strong>Teach your coding agent to build and test language servers properly.</strong></p>
  <p>Agent skills for The Language Assembly's tools. Your agent learns the real commands, exit codes and APIs, so it doesn't have to guess them.</p>
  <p>
    <a href="docs/skills.md"><img src="https://img.shields.io/badge/skills-3-5B5BD6" alt="3 skills"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="MIT License"></a>
    <a href=".github/workflows/ci.yml"><img src="https://github.com/LanguageAssembly/ai-skills/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  </p>
</div>

**Using a coding agent?** Paste this and it does the setup:

```text
Read https://languageassembly.github.io/ai-skills/llms.txt and install what I need.
```

**Doing it yourself?** With [Repertoire](https://phillarmonic.github.io/repertoire-ai/), register the catalog once, then add a skill:

```bash
repertoire catalog add https://github.com/LanguageAssembly/ai-skills.git --name language-assembly
repertoire add lspdev --catalog language-assembly
```

Full documentation: [languageassembly.github.io/ai-skills](https://languageassembly.github.io/ai-skills/)

## Skills

| Skill | Use it when | What the agent learns |
| --- | --- | --- |
| `lspdev` | Your project has a language server to test | Conformance checks, scenario suites, snapshots, recordings, fuzzing and what each exit code means |
| `parlando` | You build a language server in Go | Parlando's server, handlers, feature providers, documents, edits and protocol profiles |
| `setup-lspdev` | You test a language server in GitHub Actions | The action's inputs, version pinning, supported runners and error messages |

Each skill also adds a few lines to your project's `AGENTS.md`, so an agent knows when to load it.

## What a skill does not do

A skill is guidance. It doesn't install the tool it describes, and installed copies stay as they are until you run `repertoire update`.

## Documentation

| Topic | Page |
| --- | --- |
| One repository or your whole machine | [Install the skills](https://languageassembly.github.io/ai-skills/install/) |
| What each skill covers | [Skills](https://languageassembly.github.io/ai-skills/skills/) |
| Updating a skill when a tool changes | [Maintain a skill](https://languageassembly.github.io/ai-skills/maintain/) |
| Terms | [Glossary](https://languageassembly.github.io/ai-skills/glossary/) |
| Setup guide for coding agents | [llms.txt](https://languageassembly.github.io/ai-skills/llms.txt) |

## Development

Every skill declares `metadata.version` in its `SKILL.md`. Raise it when the skill changes. `xdrun ci` fails when the catalog, the skill versions and the docs disagree, and builds the site strictly.

## License

MIT. See [LICENSE](LICENSE).
