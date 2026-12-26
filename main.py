"""Write the perfume recipe to /output/entry.txt."""

import os

TEXT = (
    "Midnight Bloom (50g concentrate): vanilla absolute 16g, coffee absolute 10g, "
    "patchouli oil 6g, cedarwood oil 5g, jasmine absolute 5g, orange blossom "
    "absolute 4g, pear essence 3g, pink pepper oil 1g. Warm vanilla and coffee "
    "together until fluid; stir in patchouli and cedar, then jasmine, orange "
    "blossom and pear; add pink pepper last. Coffee's dry bitterness cuts "
    "vanilla's sweetness, keeping it dark and gourmand—not a café drink—while "
    "white florals glow above a woody base. Seal in amber glass and macerate "
    "14 days in darkness, shaking daily for the first week. Dilute to 15% in "
    "perfumer's alcohol or carrier oil before use. Patch-test on the inner "
    "elbow for 24 hours; avoid broken skin and stop if irritation occurs."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
