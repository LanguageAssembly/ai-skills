---
description: "Definitions for the terms the skills catalog documentation uses."
---

# Glossary

The first use of a term on any other page links here.

## Agent skill

A folder of instructions, and sometimes files to copy, that a coding agent loads when a task matches its description.

<!-- zensical-glossary-aliases: agent skills -->

## Catalog

A Git repository that lists skills in a `repertoire.yaml` file, so they can be installed by name. This repository is one.

## Repertoire

The command-line tool that installs skills from a catalog into each coding agent you use, and keeps track of their versions.

## Target

One coding agent's skills folder that Repertoire installs into.

<!-- zensical-glossary-aliases: targets -->

## Lockfile

`repertoire.lock.json`, which records the exact catalog commit each project skill was installed from.

## Pointer

A short section a skill adds to a project's `AGENTS.md`, telling an agent when to load the skill.

## Scenario suite

A file of test cases for a language server, run by `lspdev test`.

<!-- zensical-glossary-aliases: scenario suites -->

## Language server

A program that gives an editor hovers, diagnostics, completions and other features for a language, over the Language Server Protocol.

<!-- zensical-glossary-aliases: language servers -->

## Exit code

The number a command exits with. lspdev gives each kind of outcome its own number, so an agent can act on it without reading the text.

<!-- zensical-glossary-aliases: exit codes -->
