# Security Policy

## Reporting

Do not open a public issue for a suspected credential exposure or other
security defect. Use the repository's private GitHub Security Advisory
form and include the affected path, commit, impact, and a minimal
reproduction. Do not include live credentials.

## Supported Versions

The current release line is `0.1.x`. This repository is a research
artifact and does not operate a hosted service.

## Credential Handling

- Provider credentials belong only in an ignored local `.env` or the
  process environment.
- Never paste credentials into prompts, run records, issues, or release
  notes.
- Run the full-history scan in
  [the public release checklist](docs/public-release-checklist.md)
  before publishing history or generated artifacts.
- If a credential enters Git history, revoke it first; history rewriting
  alone is not credential rotation.
