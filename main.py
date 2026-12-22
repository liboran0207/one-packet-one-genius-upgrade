"""Entry for One Packet, One Genius Upgrade on make.fun."""

import os
from pathlib import Path

ENTRY = (
    "Cook the noodles in half the water, then whisk in butter, an egg yolk "
    "and the seasoning off the heat until the broth becomes a silky, "
    "glossy sauce clinging to every strand."
)


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    return entry_path


def main() -> None:
    assert 0 < len(ENTRY) <= 180
    assert "\n" not in ENTRY
    write_entry()
    print(ENTRY)


if __name__ == "__main__":
    main()
