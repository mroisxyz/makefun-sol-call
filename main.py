import os

ENTRY = "SOL $55-57 tomorrow: after today's -15.4% flush to $56.52, forced deleveraging is mostly spent, and $55 is the shelf where liquidation bids meet round-number support; thin weekend liquidity keeps price coiling there. Invalidation: a close under $54 opens $50."

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
