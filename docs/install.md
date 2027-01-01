---
description: "Install The Language Assembly's agent skills with Repertoire, for one repository or for every project on your machine."
---

# Install the skills

You need [Repertoire](https://phillarmonic.github.io/repertoire-ai/), the command-line tool that installs agent skills.

## For one repository

Use this when a team or CI should all have the same version. In the root of the repository:

```bash
repertoire --project catalog add https://github.com/LanguageAssembly/ai-skills.git --name language-assembly
repertoire --project add lspdev --catalog language-assembly
```

Commit `repertoire.yaml` and `repertoire.lock.json`. Everyone else then runs `repertoire bootstrap` and gets the same commit.

## For every project on your machine

```bash
repertoire catalog add https://github.com/LanguageAssembly/ai-skills.git --name language-assembly
repertoire add lspdev --catalog language-assembly
```

Install several at once by separating them with commas: `lspdev,parlando,setup-lspdev`.

## Check the result

```bash
repertoire show lspdev
```

The catalog should be `language-assembly`, and each target should say `intact`. Add `--project` to look at a repository's own copy. Start a new agent session afterwards, because most agents load skills when a session starts.

## Get updates

```bash
repertoire update
```

## Move from the phillarmonic catalog

The `lspdev` and `parlando` skills used to be in `phillarmonic/ai-skills`. To replace a copy installed from there, register this catalog and run:

```bash
repertoire add lspdev,parlando --catalog language-assembly --force
```

`--force` also replaces any edits you made to the installed copies. In a repository, change `catalog: phillarmonic` to `catalog: language-assembly` for these skills in `repertoire.yaml`, and add the catalog under `catalogs`:

```yaml
catalogs:
  language-assembly:
    source: "https://github.com/LanguageAssembly/ai-skills.git"
```
