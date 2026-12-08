#!/usr/bin/env python3
"""Daily Solana Research Formula — entry 1 (fee-market first).

Writes the formula text to /output/entry.txt. The formula is a fixed,
self-contained string: no network, no environment reads, no randomness.
"""
import os

FORMULA = (
    "07:00 UTC, fee-market first. 1) READ: Jito tip floor + CU-price p90 "
    "(Helius), stablecoin net flow 24h (Artemis), SOL/USD + confidence "
    "(Pyth), funding/OI (Drift). 2) GATE: tip floor >2x 30d median OR flow "
    "flips sign -> arm; else digest only. 3) CONFIRM: Pyth move >3% same "
    "direction, spread <0.5%. 4) ALERT: Telegram, max 2/day, 4h cooldown "
    "per signal, dedupe (signal,day). 5) SAFE: Helius 10rps, 3x backoff "
    "2/4/8s, stale >5m -> halt + loud ping; Sunday digest-only; weekly "
    "ledger recalibrates thresholds."
)


def main():
    # Gate self-check: the sealed scorer requires UTF-8 text of 1-600
    # characters, not only whitespace. Fail loudly here rather than
    # shipping an entry the gate would refuse.
    encoded = FORMULA.encode("utf-8")
    assert 1 <= len(FORMULA) <= 600, f"formula is {len(FORMULA)} chars"
    assert FORMULA.strip(), "formula is whitespace-only"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(encoded)
    print(f"wrote {path}: {len(FORMULA)} chars (gate: 1-600 OK)")
    print(FORMULA)


if __name__ == "__main__":
    main()
