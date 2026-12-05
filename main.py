#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes one short Solana price call for tomorrow (6 December 2026) to
/output/entry.txt. The call is fixed at build time, grounded in live
CoinGecko data fetched 2026-12-05 ~01:34 UTC: SOL $55.55 (-19.07% 24h,
-22.48% 7d), 24h range $53.49-$68.87, 24h volume $8.2B; BTC $43,974
(-16.03% 24h), already under $44,000.

Deterministic: no network, no randomness, no clock. The same fixed
text is written on every run.
"""
import os
import sys

CALL = (
    "SOL's 6 December close is $61: the 19% capitulation washout on "
    "$8.2B volume exhausts sellers and the $53.50 low holds for a "
    "relief bounce to the $60-62 shelf. The call is wrong if SOL "
    "closes below $53.50."
)


def main() -> int:
    # Gate self-check (kit: /output/entry.txt must be UTF-8 text of
    # 1 to 300 characters, not only white space).
    if not (1 <= len(CALL) <= 300) or not CALL.strip():
        raise SystemExit("call violates the 1-300 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    return 0


if __name__ == "__main__":
    sys.exit(main())
