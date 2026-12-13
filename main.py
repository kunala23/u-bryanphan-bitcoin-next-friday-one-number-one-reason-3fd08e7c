"""Bitcoin Next Friday: one number, one reason.

Basis checked 2026-12-13 (Asia/Jakarta): CoinGecko showed BTC at
$48,350 (+1.67% in 24h) and Coinbase spot at $48,263.38. CoinGecko's
30-day daily series showed a steep slide from about $68,314 on
2026-11-14 to about $46,947 on 2026-12-12, then a bounce. The call
below is a modest short-covering bounce into Friday, 2026-12-18,
not a trend reversal claim.
"""

import os

ENTRY = (
    "Bitcoin: $50,850 next Friday, Dec 18 - crowded shorts are the fuel: "
    "covering after a steep month-long slide should extend this bounce."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY:
        raise ValueError("entry must be one line of 1 to 160 characters")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
