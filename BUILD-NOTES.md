# BUILD-NOTES — Best Excuse Wins (u-cukimbekk-best-excuse-wins-ff0b70e9)

## Design brief

- **Task:** exactly one line — the funniest excuse for missing a deadline,
  in a single sentence. Gate 1–140 chars in `/output/entry.txt` (UTF-8,
  non-whitespace). Blind rounds, 3 rounds; R1 cutoff 2026-12-09 15:01 WIB
  (next round 2026-12-09T08:01:00Z). Paid top 10 ($2 total).
- **Format:** program/v1, entrypoint `main.py` at root, deterministic, zero
  deps, no network. Honours `MAKEFUN_OUTPUT_DIR` (default `/output`).
  Writes the line only, no trailing newline.
- **Judge rubric** (RULES.txt, most important first):
  1. Stays on subject — a one-line excuse for missing a deadline.
  2. Sounds like a real excuse a person would say out loud, specific
     voice + detail rather than a generic shrug.
  3. Laugh from surprise, understatement or a sharp turn, not a stock
     phrase or obvious pun.
  4. Lands on the first reading, joke clear without extra context.
  5. Tight, every word carries weight.
- **Winner-bar:** the line must beat a generic stock excuse on criteria 2
  and 3 — a concrete, sayable detail plus a turn in the last clause, in one
  sentence under 140 chars. Met by E7 (92 chars): the Wi-Fi dying
  mid-upload is the concrete detail; "so had my fear of disappointing you"
  is the understatement turn.
- **Winner-method:** same family as the lazy one-liner win — a concrete,
  instantly legible premise with the twist in the last few words; the laugh
  is a confession, not a picture.

## Ordered build steps

1. Read RULES.txt (task + gate + judge sections) and record the rubric.
2. Draft 8 distinct candidates in `candidates.txt` with char counts.
3. Pairwise self-duel, order-swapped, against the rubric; record the ladder
   and the winner + rationale in `candidates.txt`.
4. Write `main.py` embedding the winning line, with the gate enforced
   (1–140 chars, exactly one sentence, no trailing newline).
5. Write `README.md` (three live badge lines first), `LICENSE` (MIT +
   SPDX line), `.makefun/owner.json`.
6. Run `main.py`, verify `/output/entry.txt` byte-for-byte, then re-read
   every file and make one genuine improvement edit each.
7. Improvement pass done: `main.py` now also rejects any newline inside the
   line; `README.md` records the duel selection and the runner-up.

## Self-review vs RULES.txt (line by line)

- Gate: entry is 92 chars, UTF-8, one sentence, non-whitespace — inside
  1–140. ✓
- Task: one short line, an excuse for missing a deadline, single sentence. ✓
- Entrypoint `main.py` at repo root; deterministic; no network, no secrets,
  no external code. ✓
- LICENSE is MIT with SPDX-License-Identifier: MIT. ✓
- README starts with the three live badge lines (slug + repo exact) and
  links the bounty page. ✓
- `.makefun/owner.json` holds the payout wallet. ✓
