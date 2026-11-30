# Changelog

All notable changes to this repository are recorded here
(format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)).
This repository holds the public README, privacy policies and review
sample files of the SY app suite; the version tracks the repository
itself, not any app.

## [0.1.1] - 2026-11-30

### Security
- Commits now refuse a non-public author or committer e-mail (audit L1).
  New `tools/check-public.py` (standard library only) and
  `.githooks/pre-commit`, which runs it. The repository-local
  `user.email` is set to the public contact address. Commits already
  published keep the old address; rewriting them is the owner's decision.

## [0.1.0] - 2026-11-30

### Added
- `VERSION` and this changelog.
- Security audit records under `docs/security/` (threat model, static
  analysis, findings table).
