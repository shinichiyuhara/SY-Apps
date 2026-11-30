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
  archives
          Sample archives must not carry who made them: tar entries need an
          empty owner / group name and uid / gid 0, no extended attributes
          (pax xattr records), and no macOS metadata entries (`._*`,
          `__MACOSX/`, `.DS_Store`) in tar or zip (audit L2).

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


APPLE_META = re.compile(r"(^|/)(\._[^/]*|__MACOSX(/.*)?|\.DS_Store)$")
TAR_SUFFIXES = {".tar": "r:", ".tzst": "r:zst", ".tgz": "r:gz", ".txz": "r:xz"}
ZIP_SUFFIXES = {".zip", ".cbz"}


def tracked_files() -> list[Path]:
    return [ROOT / f for f in git("ls-files", "-z").split("\0") if f]


def check_archives() -> list[str]:
    """L2: no owner names, xattrs or AppleDouble entries in sample archives."""
    import tarfile
    import zipfile

    problems = []
    for path in tracked_files():
        rel = path.relative_to(ROOT)
        suffix = path.suffix.lower()
        if suffix in TAR_SUFFIXES:
            try:
                with tarfile.open(path, TAR_SUFFIXES[suffix]) as t:
                    for m in t:
                        if APPLE_META.search(m.name):
                            problems.append(f"{rel}: macOS metadata entry {m.name!r}")
                        if m.uname or m.gname or m.uid or m.gid:
                            problems.append(f"{rel}: {m.name!r} records an owner (uid/gid/uname/gname)")
                        xattrs = [k for k in m.pax_headers if "xattr" in k.lower()]
                        if xattrs:
                            problems.append(f"{rel}: {m.name!r} carries extended attributes")
            except (tarfile.TarError, OSError) as e:
                problems.append(f"{rel}: cannot read as tar ({e.__class__.__name__}: {e})")
        elif suffix in ZIP_SUFFIXES:
            try:
                with zipfile.ZipFile(path) as z:
                    for name in z.namelist():
                        if APPLE_META.search(name):
                            problems.append(f"{rel}: macOS metadata entry {name!r}")
            except (zipfile.BadZipFile, OSError) as e:
                problems.append(f"{rel}: cannot read as zip ({e})")
        else:
            continue
        if VERBOSE:
            print(f"ok: scanned {rel}")
    return problems


CHECKS = {
    "ident": check_ident,
    "archives": check_archives,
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
