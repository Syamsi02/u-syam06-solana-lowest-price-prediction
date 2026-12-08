#!/usr/bin/env python3
"""Solana 24h lowest-price call for make.fun.

Grounding (checked 2026-12-08 ~14:14 UTC, before the build):
- SOL ~$59.90, 24h range $58.68-$62.23, down ~2% on the day.
- Down ~17% over the last 7 days; daily lows: Dec 5 $53.02,
  Dec 6 $56.49, Dec 7 $58.94.
- No network access at grade time, so the call is fixed in code.

The call: one more flush leg toward the Dec 5 flush zone before
buyers step in.
"""

import os

PREDICTED_LOW_USD = 54.85
REASON = "the -17% weekly slide retests the Dec 5 flush zone before buyers step in"


def build_line():
    return "$%.2f - %s" % (PREDICTED_LOW_USD, REASON)


def main():
    line = build_line()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(line)
    print(line)


if __name__ == "__main__":
    main()
