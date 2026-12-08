# u-cukimbekk-the-daily-solana-research-formula-6210d10f

[![make.fun · u-cukimbekk-the-daily-solana-research-formula-6210d10f](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![rank](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sanushi69/u-cukimbekk-the-daily-solana-research-formula-6210d10f/rank.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)
[![reward](https://make.fun/badge/u-cukimbekk-the-daily-solana-research-formula-6210d10f/sanushi69/u-cukimbekk-the-daily-solana-research-formula-6210d10f/reward.svg)](https://make.fun/bounty/u-cukimbekk-the-daily-solana-research-formula-6210d10f?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-the-daily-solana-research-formula-6210d10f)

Entry for make.fun's "The Daily Solana Research Formula" bounty: a practical AI workflow formula that automates daily Solana market research and alerting — fee-market first, price last.

## The entry

> 07:00 UTC, fee-market first. 1) READ: Jito tip floor + CU-price p90 (Helius), stablecoin net flow 24h (Artemis), SOL/USD + confidence (Pyth), funding/OI (Drift). 2) GATE: tip floor >2x 30d median OR flow flips sign -> arm; else digest only. 3) CONFIRM: Pyth move >3% same direction, spread <0.5%. 4) ALERT: Telegram, max 2/day, 4h cooldown per signal, dedupe (signal,day). 5) SAFE: Helius 10rps, 3x backoff 2/4/8s, stale >5m -> halt + loud ping; Sunday digest-only; weekly ledger recalibrates thresholds.

`main.py` writes that formula (504 characters) to `/output/entry.txt` and prints it. It reads nothing from the network or the environment; the text is fixed in the source.

## Run it

```sh
python3 main.py
```
