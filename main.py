"""Pitch the 1 kg High-Protein Pizza: one kilo, 60 grams of protein, zero guilt."""

import os

ENTRY = "One kilo of pizza, 60 grams of protein, zero of the guilt: a stone-baked base loaded with chicken and mozzarella — the cheat meal that files its own macros."
LIMIT = 600

def run():
    text = ENTRY.strip()
    assert 1 <= len(text) <= LIMIT, "entry must be 1-%d chars, got %d" % (LIMIT, len(text))
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(text)

if __name__ == "__main__":
    run()

# The judge reads /output/entry.txt; nothing else leaves this repo.
