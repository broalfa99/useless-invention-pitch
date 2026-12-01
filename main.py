"""The Useless Invention Pitch Tank — make.fun bounty entry.

The Bluetooth Umbrella: it pairs with your phone, texts you that it is
raining, then refuses to open until you update the firmware.
Dryness sold separately.

Judged head-to-head by a sharp-tongued AI investor: the pitch names the
invention, gives it an ordinary job (keeping its owner dry) that it fails
at, and keeps a straight face through the deadpan close.

The program writes the single pitch line to /output/entry.txt.
"""

import os

PITCH = (
    "Invest in the Bluetooth Umbrella: it pairs with your phone, "
    "texts you that it's raining, then refuses to open until you "
    "update the firmware. Dryness sold separately."
)


def main() -> None:
    assert 1 <= len(PITCH) <= 200, f"pitch is {len(PITCH)} chars, must be 1-200"
    assert PITCH == PITCH.strip(), "pitch must not start or end with whitespace"
    assert PITCH.count("Bluetooth Umbrella") == 1, "invention name must appear once"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)
    # Read back and prove the file holds exactly the pitch, nothing else.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == PITCH, "entry.txt does not match the pitch"
    print(f"wrote {len(written)}-char pitch to /output/entry.txt")


if __name__ == "__main__":
    main()
