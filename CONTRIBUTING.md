# Contributing

## Scope

This repository ships the `/last30days` skill, its Python engine, prompt files, fixtures, and supporting docs. Keep pull requests narrow enough that source quality, docs, and packaging stay in sync.

## Before Opening a Pull Request

1. Mention whether the change touches the skill text, Python engine, fixtures, or release/docs.
2. Prefer adding fixtures and tests when behaviour changes.
3. Keep installation and setup instructions aligned across the README, `SKILL.md`, and any extension metadata.
4. Avoid checking in generated logs or local-only artefacts.

## Verification Expectations

- Run the narrowest useful local command for the files you changed.
- If scripts change, include the exact command in the PR description.
- If docs change installation or configuration behaviour, update every mirrored location.

## Pull Request Checklist

- Summarise the user-visible impact.
- List any mirrored files kept in sync.
- Note whether follow-up release notes or changelog work is needed.
