"""Bitcoin Price Call: One Number, One Case (make.fun).

Entry: one short text (at most 280 characters) giving a specific BTC/USD
price for the target hour - 13:49 UTC, Saturday 5 December 2026 (20:49 WIB,
the bounty deadline hour; the bounty page states no other hour) - plus a
sentence or two of reasoning behind that number.

The call was chosen by a 6-candidate pairwise tournament judged with the
Caffeine inference router against the house judge's brief: how definite the
call is, how concrete the reasoning is, how clearly the reasoning leads to
that number, how the entrant handles risk, and how tightly it is written.
Candidate F won the final 6-4, confirmed in a repeat with the order swapped.

Fresh price grounding (Fri 4 Dec 2026, ~05:34 UTC): BTC ~$51,700 USDT
(Finnhub/Binance), down 10.4% in 24h after crashing from ~$59.5k to a
$50.9k low on US quantum-encryption warnings that wiped ~$200B off crypto
and triggered $2.64B of liquidations. The winning call bets the scare is
overdone and weekend dip-buying lifts BTC back toward the $55k midpoint.

Running this script writes the entry text to /output/entry.txt.
Deterministic, stdlib only, no network, no secrets. Verified 4 Dec 2026:
two back-to-back runs produced byte-identical output (sha256
bb8a152fb0bdafd7da276bd97801af7e2ecfe57410d80837a5310a1cdc29bdce, 273 bytes).
"""

import os

TEXT = (
    "BTC/USD $55,200 at 13:49 UTC Sat 5 Dec. The quantum scare is overdone "
    "- no protocol change, just headlines - and the $59.5k to $50.9k flush "
    "cleared $2.64B of weak leverage; weekend dip-buying lifts BTC back "
    "toward the $55k midpoint. Risk: fresh NSA headlines renew selling."
)


def main() -> None:
    assert 1 <= len(TEXT) <= 280, f"entry must be 1-280 chars, got {len(TEXT)}"
    assert "$55,200" in TEXT, "entry must state the called price"
    assert "13:49 UTC Sat 5 Dec" in TEXT, "entry must state the target hour"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
