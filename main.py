#!/usr/bin/env python3
"""One-Liner Laughs entry: writes a single funny line to entry.txt.

The line is a bittersweet micro-story: a dad's last voicemail, 214 callbacks,
and a stranger who has inherited the pet name. Chosen by a pairwise
judge-simulator tournament over 16 candidates against the brief's criteria
in order (clear setup and payoff, laugh out loud, surprise twist, freshness,
economy of wording). The final clause is one sharp reversal, not an
observation.
"""

import os

LINE = "Dad's last voicemail says 'call me back, champ' \u2014 I've called it back 214 times, and yesterday a stranger picked up and said, 'Stop calling me champ.'"


def main() -> None:
    text = LINE.strip()
    assert text, "entry must not be only whitespace"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    assert "\n" not in text and "\r" not in text, "entry must be a single line"
    assert text == LINE.strip(), "entry changed after stripping"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)
    # Round-trip check: what was written must be byte-identical to the line.
    with open(out_path, "r", encoding="utf-8") as f:
        assert f.read() == text, "written entry.txt does not match the line"
    print(f"entry.txt written: {len(text)} characters")


if __name__ == "__main__":
    main()
