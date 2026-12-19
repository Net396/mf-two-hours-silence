"""Entry: two hours late, one perfect excuse.

One short text message under 25 words, written to
entry.txt in the output directory. It sounds like a real
panicked text to a boss, with the betrayal saved for last.
"""
import os

# Revised: under 25 words, reads like a real boss text.
TEXT = (
    "Boss, I woke up two hours late because my alarm and I "
    "are in a committed relationship and it chose silence today."
)


def check_line(line):
    # A boss text, not an essay: address first, betrayal
    # by alarm clock last, everything else squeezed out.
    words = line.split()
    assert words[0] == "Boss,"
    assert words[-1] == "today."
    assert "silence" in words
    return line


def main():
    check_line(TEXT)
    assert "\n" not in TEXT and len(TEXT.split()) < 25, TEXT
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
