import os

ENTRY = (
    "Opium Pantry (inspired-by) — 30g. Perfumer's alcohol 23.70g; black coffee CO2 1.56g; "
    "vanilla oleoresin 1.86g; jasmine absolute 0.45g; orange blossom absolute 0.48g; "
    "pear fragrance oil 0.60g; pink pepper essential oil 0.15g; patchouli essential oil 0.66g; "
    "cedarwood essential oil 0.54g. Coffee is black, bitter, unsweetened; vanilla is the warm "
    "floor beneath it, so the gourmand depth never turns cafe-sweet. Dissolve "
    "coffee/vanilla/patchouli/cedar in alcohol, add florals, then pear/pepper last. Dark bottle: "
    "macerate 21 days, shake daily; filter, cure 7 days. Patch-test inside elbow 24h; discontinue "
    "if irritation. Flammable, external only. Label/date; start with one spray. Pink pepper/pear "
    "are the brief sparkle; coffee, vanilla, patchouli and cedar are the long drydown."
)


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
