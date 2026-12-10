"""Session-expired one-liner entry.

Writes exactly one line (<=199 chars) to /output/entry.txt: the
'your session has expired, please log in again' notice rewritten as
funny and as painful as possible. Deterministic, stdlib only.
"""

import os

LINE = (
    "I hit save at 2:14 a.m. after three hours; my session expired, "
    "and the login screen smiled: your work is now a password hint."
)


def main():
    # Zero-defect pre-check: the sealed scorer rejects anything that is
    # not exactly one line of 1-199 characters, so fail loudly here
    # instead of shipping an invalid entry.
    if "\n" in LINE or not 1 <= len(LINE) <= 199:
        raise ValueError("entry line must be one line of 1-199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
