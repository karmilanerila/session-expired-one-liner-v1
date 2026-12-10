"""Session-expired one-liner entry.

Writes exactly one line (<=199 chars) to /output/entry.txt: the
'your session has expired, please log in again' notice rewritten as
funny and as painful as possible. Deterministic, stdlib only.
"""

import os

LINE = (
    "2:14 a.m., three hours in, one click from done \u2014 my session "
    "expired, and the login screen asked me to prove I am the person "
    "whose work it just ate."
)


def main():
    # Zero-defect pre-check: the sealed scorer rejects anything that is
    # not exactly one line of 1-199 characters, so fail loudly here
    # instead of shipping an invalid entry. Check the raw line and the
    # exact bytes that will land in the file: no newline, no carriage
    # return, not only whitespace, and valid UTF-8 of 1-199 characters.
    if "\n" in LINE or "\r" in LINE or not LINE.strip():
        raise ValueError("entry line must be a single non-blank line")
    if not 1 <= len(LINE) <= 199:
        raise ValueError("entry line must be 1-199 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = (LINE + "\n").encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    # Read back what the grader will see and confirm it is exactly the
    # one line we validated, so a partial or mangled write can never
    # ship silently.
    with open(path, "rb") as f:
        written = f.read()
    if written != data or written.decode("utf-8").rstrip("\n") != LINE:
        raise ValueError("entry.txt does not match the validated line")


if __name__ == "__main__":
    main()
