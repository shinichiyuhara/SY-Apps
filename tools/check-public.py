#!/usr/bin/env python3
"""Pre-publication checks for this public repository.

This repository is published on GitHub, so anything committed here is
world-readable for good. The checks below guard against the leaks found in
the 2026-11-30 security audit (docs/security/audit-20261130.md). They use the
Python standard library only and never touch the network.

Checks:
  ident   The author / committer e-mail of the *next* commit must be one of
          the public addresses below (audit L1). A private address in a
          public commit cannot be withdrawn without rewriting history.

Usage:
  tools/check-public.py            run every check
  tools/check-public.py ident      run one check
  tools/check-public.py --verbose  also print what passed

Exit status: 0 = all checks passed, 1 = a check failed, 2 = usage error.
The pre-commit hook (.githooks/pre-commit) runs this script.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

VERSION = (Path(__file__).resolve().parent.parent / "VERSION").read_text().strip()
ROOT = Path(__file__).resolve().parent.parent

# The only addresses allowed in commit metadata. The contact address is the
# one already published in every README; GitHub's noreply form is allowed too.
PUBLIC_EMAILS = {"shinichiyuhara1@gmail.com"}
PUBLIC_EMAIL_PATTERNS = [re.compile(r"^[0-9]+\+[A-Za-z0-9-]+@users\.noreply\.github\.com$")]

VERBOSE = False


def git(*args: str) -> str:
    return subprocess.run(
        ["git", *args], cwd=ROOT, check=True, capture_output=True, text=True
    ).stdout


def email_is_public(email: str) -> bool:
    return email in PUBLIC_EMAILS or any(p.match(email) for p in PUBLIC_EMAIL_PATTERNS)


def check_ident() -> list[str]:
    """L1: the identity git would record for the next commit must be public."""
    problems = []
    for var in ("GIT_AUTHOR_IDENT", "GIT_COMMITTER_IDENT"):
        ident = git("var", var).strip()
        m = re.search(r"<([^>]*)>", ident)
        email = m.group(1) if m else ""
        if not email_is_public(email):
            # Do not echo the address: this output may be pasted somewhere.
            problems.append(
                f"{var}: e-mail is not a public address; set "
                "`git config user.email` to the contact address in README.md"
            )
        elif VERBOSE:
            print(f"ok: {var} uses a public address")
    return problems


CHECKS = {
    "ident": check_ident,
}


def main(argv: list[str]) -> int:
    global VERBOSE
    names = []
    for a in argv:
        if a in ("-h", "--help"):
            print(__doc__)
            return 0
        if a in ("-V", "--version"):
            print(f"check-public {VERSION}")
            return 0
        if a == "--verbose":
            VERBOSE = True
        elif a in CHECKS:
            names.append(a)
        else:
            print(f"unknown argument: {a}", file=sys.stderr)
            return 2
    failed = False
    for name in names or list(CHECKS):
        for p in CHECKS[name]():
            print(f"FAIL [{name}] {p}", file=sys.stderr)
            failed = True
    if not failed and VERBOSE:
        print("all checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
