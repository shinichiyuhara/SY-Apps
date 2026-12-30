# Changelog

All notable changes to this repository are recorded here
(format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)).
This repository holds the public README, privacy policies and review
sample files of the SY app suite; the version tracks the repository
itself, not any app.

## [0.1.6] - 2026-12-30

### Added
- README: the warranty and liability disclaimer, in the wording of the
  MIT License. The apps stay proprietary.

### Removed
- `.githooks/` is no longer tracked; the hooks stay local.

## [0.1.5] - 2026-12-03

### Security
- Rewrote the six commits that had not been pushed yet (security audit
  L1, L3): their author / committer e-mail and the tagger of
  `security-baseline-20261130` and `v0.1.0` are now the public address;
  `.githooks/commit-msg` carries the neutral comments from the first
  commit on; a commit message no longer names a private working note.
  The file tree is unchanged. Commits already on GitHub were not
  rewritten (owner decision; see docs/security/audit-20261130.md).

## [0.1.4] - 2026-12-01

### Removed
- Demion: its README and privacy policy, and its rows in the suite
  README. Demion is a personal tool that will not be distributed, so the
  pages described a Mac App Store release that is not going to happen.

## [0.1.3] - 2026-11-30

### Security
- `.githooks/commit-msg`: replaced comments that named private working
  notes and another repository's history with a neutral explanation;
  the hook's behaviour is unchanged (audit L3). `tools/check-public.py`
  gains a `leaks` check (local home and working-folder paths, iCloud
  paths, private convention file names, credential-shaped strings) over
  every tracked text file, run by the pre-commit hook.

## [0.1.2] - 2026-11-30

### Security
- Rebuilt `skopeion/Skopeion-Sample.tar` and `.tzst` without the local
  account and group name, the macOS extended attributes and the
  AppleDouble `._*` entries (audit L2). The four page images and their
  timestamps are byte-for-byte unchanged. `tools/check-public.py` gains
  an `archives` check for tar and zip samples.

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
