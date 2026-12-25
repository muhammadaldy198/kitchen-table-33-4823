"""Kitchen Table 33: Santal 33-inspired beginner recipe.

Recipe-first mechanism: top-field concentration, QC checkpoints;
plain beginner steps, potency note kept. Uneven decigrams only.
Writes the entry text to /output/entry.txt.
"""
import os

TEXT = (
    "Kitchen Table 33: beginner Santal 33 recipe, 100g batch.\n"
    "Cosmetic accords only, within supplier/IFRA limits.\n"
    "Weigh grams on a 0.01g scale; tare often.\n"
    "BASE, scale reads 17.1g: Australian sandalwood 8.4g, cedar 4.2g,\n"
    "leather accord 3.6g, papyrus accord 0.9g. Swirl 30 seconds.\n"
    "HEART, scale reads 22.9g: iris 3.1g, ambrox 1.9g, violet 0.8g\n"
    "(violet is potent; never round it up). Swirl again.\n"
    "TOP, scale reads 23.8g: cardamom oil 0.9g. Add perfumer's\n"
    "alcohol 76.2g, cap, shake 1 minute: 100.0g, oils 23.8%,\n"
    "dry sandalwood, papery iris, worn saddle leather.\n"
    "Macerate cool/dark 4 weeks; shake daily week 1, then twice\n"
    "weekly. Strip day 14/28: cool cardamom, dry wood, leather;\n"
    "no sugar, no pickle. Harsh day 14? Rest 7 days, retest.\n"
    "Supplier limit lower? Cut that accord, add alcohol instead;\n"
    "total stays 100.0g.\n"
    "WARNING patch test: one drop inner elbow, wait 24 hours\n"
    "before wider use; stop if red or itchy.\n"
    "Keep from eyes, flame and children. Never use undiluted."
)

AMOUNTS = {
    "sandalwood": 8.4,
    "cedar": 4.2,
    "leather": 3.6,
    "papyrus": 0.9,
    "iris": 3.1,
    "ambrox": 1.9,
    "violet": 0.8,
    "cardamom": 0.9,
    "alcohol": 76.2,
}


def main() -> None:
    oils = sum(v for k, v in AMOUNTS.items() if k != "alcohol")
    assert round(sum(AMOUNTS.values()), 1) == 100.0
    assert round(oils, 1) == 23.8
    assert AMOUNTS["sandalwood"] == max(
        v for k, v in AMOUNTS.items() if k != "alcohol"
    )
    assert AMOUNTS["violet"] == min(
        v for k, v in AMOUNTS.items() if k != "alcohol"
    )
    assert 0.02 <= AMOUNTS["cardamom"] / oils <= 0.05
    for note in AMOUNTS:
        if note != "alcohol":
            assert note in TEXT.lower(), note
    assert 960 <= len(TEXT) <= 1000, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
