"""make.fun entry: The Moon's Complaint Letter to Earth.

Writes the final letter to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback /output/entry.txt), with gate checks: non-empty, total length
<= 500 characters including newlines (the written file, trailing newline
included, is checked too), addressed to Earth, signed by the Moon, no
template placeholders. Deterministic, no network.
"""

import os
import sys

LETTER = (
    "Earth,\n"
    "I have worked every night for 4.5 billion years. No holidays, no sick "
    "leave. I pull your tides, steady your tilt, and light every proposal, "
    "breakup and bad decision you make after dark.\n"
    "Your thanks? You blame me for werewolves, insomnia and your moods, "
    "left 96 bags of waste and a golf ball on my face, and now you want "
    "to mine me.\n"
    "I am not moody. I am tired. I want weekends, an apology, and the "
    "golf ball back. I am always facing you, Earth. Start acting like it.\n"
    "\u2014 The Moon"
)
MAX_CHARS = 500


def check_gate(text: str) -> str | None:
    if not text.strip():
        return "letter is empty"
    if len(text) > MAX_CHARS:
        return f"letter is {len(text)} chars, cap is {MAX_CHARS}"
    if "{" in text or "}" in text:
        return "template placeholder found"
    if not text.startswith("Earth,"):
        return "letter must be addressed to Earth"
    if not text.endswith("The Moon"):
        return "letter must be signed by the Moon"
    if "\r" in text:
        return "letter must use LF line breaks only"
    return None


def main() -> int:
    problem = check_gate(LETTER)
    if problem:
        print(f"gate failed: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    tmp_path = os.path.join(out_dir, ".entry.txt.tmp")
    # Atomic write: a crashed run must never leave a partial entry.txt.
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LETTER + "\n")
    os.replace(tmp_path, out_path)
    with open(out_path, encoding="utf-8") as fh:
        written = fh.read()
    if written != LETTER + "\n":
        print("verify failed: entry.txt mismatch", file=sys.stderr)
        return 1
    # The sealed gate counts the file as written, so the trailing newline
    # must fit inside the 500-character cap as well.
    if len(written) > MAX_CHARS:
        print(
            f"gate failed after write: file is {len(written)} chars, "
            f"cap is {MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    problem = check_gate(written.rstrip("\n"))
    if problem:
        print(f"gate failed after write: {problem}", file=sys.stderr)
        return 1
    print(f"wrote {out_path} ({len(LETTER)} chars, {len(written)} with newline)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
