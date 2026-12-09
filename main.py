# Best Excuse Wins (u-cukimbekk-best-excuse-wins-ff0b70e9)
# Gate: /output/entry.txt, UTF-8, 1-140 chars, single sentence, an excuse
# for missing a deadline.
# Judge (most important first): (1) stays on subject - a one-line excuse for
# missing a deadline; (2) sounds like a real excuse a person would say out
# loud, specific voice + detail; (3) laugh from surprise, understatement or a
# sharp turn, not a stock phrase or obvious pun; (4) lands on first reading;
# (5) tight, every word carries weight.
# Winner-bar: the line must beat a generic stock excuse on criteria 2 and 3 -
# a concrete, sayable detail plus a turn in the last clause, in one sentence
# under 140 chars. The winner was duel-selected from 8 candidates in
# candidates.txt (E7, 92 chars).
# Why the winner beats the runner-up: E5's laugh is a picture (a laptop
# booting in a language I do not speak); E7's laugh is a confession -
# "so had my fear of disappointing you" is understatement a real person would
# say out loud, and the Wi-Fi dying mid-upload is the most concrete detail.
"""Write the winning excuse for missing a deadline to /output/entry.txt."""

import os

LINE = "My Wi-Fi died mid-upload, and by the time it came back, so had my fear of disappointing you."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def run() -> str:
    # Gate: 1-140 characters, non-whitespace, single sentence. Fail loudly
    # instead of writing an entry the sealed scorer would reject.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise ValueError(f"LINE must be 1-140 characters, got {len(LINE)}")
    if LINE.count(".") != 1 or not LINE.endswith("."):
        raise ValueError("LINE must be exactly one sentence")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("LINE must be a single line")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    return OUTPUT_PATH


if __name__ == "__main__":
    run()
