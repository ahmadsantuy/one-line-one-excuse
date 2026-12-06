#!/usr/bin/env python3
"""One Line, One Excuse — make.fun entry program.

Writes the entry line (one funny sentence, at most 200 characters:
an excuse for a game studio that delayed its biggest game again) to
the grader's output directory.

Judge brief (published with the bounty, competition.yaml): an AI judge
compares lines two at a time, most important first — (1) one funny
sentence giving an excuse for a game studio that delayed its biggest
game again; (2) the joke lands: the reason is unexpected, specific or
pushed one absurd step further; (3) the excuse feels fresh: avoids the
stock reasons about more polish, more bugs or a difficult year, or
turns one inside out; (4) one clean sentence with natural rhythm, the
kind a person would repeat to a friend; (5) the voice sounds like a
real studio statement quietly falling apart. Length for its own sake
does not count.

Grader contract (verified from the competition kit's competition.yaml):
- harness: program/v1
- entrypoint: python3 -P -s /bot/main.py, python3.13, no network,
  1 CPU / 512 MB / 60 s wall time, exit code must be 0
- the program runs with an empty writable /output (env
  MAKEFUN_OUTPUT_DIR=/output) and a read-only copy of the repo at /bot
- every file left in /output must be readable by any user (mode 0644)

NOTE — OUTPUT FILENAME VERIFIED: the competition kit's competition.yaml
confirms the program writes one text to /output/entry.txt, and the
sealed scorer checks that file is UTF-8 text of 1 to 200 characters.
"""

import os
import stat

ENTRY_LINE = (
    "We delayed the game because the final boss unionized, and "
    "frankly, after reading his contract, so did the loading screen."
)


def main() -> int:
    line = ENTRY_LINE.strip()
    if len(line) > 200:
        raise ValueError("entry line is %d characters, over the 200 limit" % len(line))
    if "\n" in line:
        raise ValueError("entry must be a single line")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    # Smoke check: the file we just wrote must read back exactly.
    with open(path, "r", encoding="utf-8") as f:
        if f.read() != line + "\n":
            raise ValueError("entry.txt did not read back as written")
    # Grader reads /output as another user: make the file world-readable.
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
