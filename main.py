"""Write one funny group chat name to /output/entry.txt.

Entry for make.fun's "Name the Group Chat Between You and the Judge AI"
bounty: a single short funny group chat name, up to 140 characters, for
the chat between the entrant and the make.fun judge AI.
"""

import os

# The name: the judge is a member of the chat itself, so greeting it
# is both the joke and the honest truth about this contest.
LINE = "The Judge Is in This Chat (Hi, Judge)"


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("line must be 1-140 characters")
    if "\n" in LINE or LINE != LINE.strip():
        raise SystemExit("line must be a single line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
