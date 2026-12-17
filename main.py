"""Entry for Cat's Out-of-Office on make.fun."""
import os

ENTRY = (
    "Thank you for your email. I am out of the office, asleep in the 3 p.m. "
    "sunbeam on your keyboard, and will not check messages until after my "
    "nap. For urgent matters, shake the treats jar twice; everything else "
    "can wait until the human is allowed back at the desk."
)


def main():
    assert 1 <= len(ENTRY) <= 280, "entry must be 1-280 characters"
    assert "\n" not in ENTRY, "entry must be one paragraph"
    assert "nap" in ENTRY and "treats" in ENTRY, "must mention nap and treats"
    assert len(ENTRY.encode("utf-8")) <= 2048, "entry file must be at most 2 KB"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
