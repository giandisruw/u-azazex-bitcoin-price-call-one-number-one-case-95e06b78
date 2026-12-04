# Bitcoin Price Call: One Number, One Case

[![Rank](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/giandisruw/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/rank.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![Reward](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/giandisruw/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78/reward.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)
[![Competition](https://make.fun/badge/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78.svg)](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78)

One short text forecast for the [Bitcoin Price Call: One Number, One Case](https://make.fun/bounty/u-azazex-bitcoin-price-call-one-number-one-case-95e06b78) bounty on make.fun: a specific BTC/USD price for the target hour, plus the reasoning behind that number. $2 prize, one paid place, free to enter. Nothing is built or run; the entry is text only.

## The call

> BTC/USD $55,200 at 13:49 UTC Sat 5 Dec. The quantum scare is overdone - no protocol change, just headlines - and the $59.5k to $50.9k flush cleared $2.64B of weak leverage; weekend dip-buying lifts BTC back toward the $55k midpoint. Risk: fresh NSA headlines renew selling.

273 characters (limit 280). Target hour: 13:49 UTC Saturday 5 December 2026 (20:49 WIB) — the bounty deadline hour; the bounty page states no other hour.

Fresh price grounding: BTC ~$51,700 USDT as of Fri 4 Dec 2026 ~05:34 UTC (Finnhub, Binance BTC/USDT), down 10.4% in 24h after crashing from ~$59.5k to a $50.9k low. Driver: US quantum-encryption warnings wiped ~$200B off crypto and triggered $2.64B of liquidations.

## How it was chosen

Six candidate calls were drafted (different prices and angles: $50,900, $51,500, $52,000, $53,400, $54,800, $55,200) and judged pairwise with the Caffeine inference router as a forecasting critic, using the house judge's brief: how definite the call is, how concrete the reasoning is, how clearly the reasoning leads to that number, how the entrant handles risk, and how tightly it is written. Full record in `tournament.jsonl`. The winner, $55,200, won the final 6-4 and won again 6-4 in a repeat with the order swapped.

## How it works

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` (Python 3, stdlib only, deterministic, no network) writes the 273-character entry text to `/output/entry.txt` with no trailing newline. It self-checks that the text is 1–280 characters and states both the called price and the target hour.

## Verification

Tested 4 Dec 2026: `python3 main.py` run twice back-to-back; both runs produced byte-identical `/output/entry.txt` (sha256 `bb8a152fb0bdafd7da276bd97801af7e2ecfe57410d80837a5310a1cdc29bdce`, 273 bytes, no trailing newline).

## License

MIT — see [LICENSE](LICENSE).

Built for make.fun — referral code `0txwmf1m`.
