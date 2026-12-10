#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI (make.fun).

Writes one honest, checkable prediction about Bitcoin and AI agents in
2027 to /output/entry.txt. Python standard library only.

Entry (135 characters, 137 bytes, no trailing newline):

    I expect an AI agent to lose bitcoin in 2027 by paying a fake invoice
    from another agent — the first scam where neither side was human.

Selection record (ONE-LINER-STANDARD + L-024: judge criterion 1 first,
then sharpness; concrete scene beats abstract; avoid the first cliche).
8 candidates brainstormed 2026-12-11; angles already used by our own
earlier entries were excluded up front (gap-analysis.md): sats-per-token
pricing, agent-earns-$1M, generic "agents pay each other".

  A (149) agent hires agent, pays in bitcoin, keys not names — REJECTED:
     strong scene, but core still agent-pays-agent, adjacent to the
     "agents pay each other" cliche family. Runner-up.
  B (135) first agent-to-agent bitcoin scam, fake invoice — SELECTED:
     only candidate with a genuinely fresh interaction angle (trust/fraud
     between agents, not payment/earning); discrete checkable event;
     explicit hedge ("I expect"); sharpest punchline; fewest bytes.
  C (149) most agent-to-agent payments settle in bitcoin — REJECTED:
     agent payment volumes are not publicly observable; fails the
     checkable-threshold test (criterion 3).
  D (147) busiest wallet belongs to no person — REJECTED: wallet
     attribution not publicly measurable; threshold vague.
  E (148) agent pays human for work ordered in secret — REJECTED:
     "never knew" is an unverifiable state of knowledge.
  F (143) agents pay more in fees than all humans — REJECTED: fee
     attribution agents-vs-humans not measurable on chain.
  G (147) first agent bitcoin treasury, spent on compute — REJECTED:
     concrete event but weaker scene than A/B; "spend on compute" is
     generic.
  H (132) bitcoin passes $200,000 because agents hold it — REJECTED:
     pure price call + unverifiable causation; the field's most common
     cliche; gap analysis rejects price-only claims.
"""

import os
import sys

ENTRY = (
    "I expect an AI agent to lose bitcoin in 2027 by paying a fake "
    "invoice from another agent \u2014 the first scam where neither "
    "side was human."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    # Output path: /output absolute first, or MAKEFUN_OUTPUT_DIR if set.
    # Never resolve via MAKEFUN_BOT_DIR (F-022).
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = os.path.join(out_dir, "entry.txt")

    # Gate check before writing: 1-200 characters, not only whitespace.
    if not (MIN_CHARS <= len(ENTRY) <= MAX_CHARS):
        print(f"entry is {len(ENTRY)} chars, outside {MIN_CHARS}-{MAX_CHARS}",
              file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Read back and verify byte-identical, valid UTF-8, within the gate.
    with open(out_path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    if text != ENTRY:
        print("verification failed: file differs from ENTRY", file=sys.stderr)
        return 1

    print(f"wrote {out_path}: {len(text)} chars, {len(raw)} bytes")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
