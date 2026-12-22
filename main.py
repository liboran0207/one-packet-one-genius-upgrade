"""Entry for One Packet, One Genius Upgrade on make.fun."""

ENTRY = (
    "Cook the noodles in half the water, then whisk in butter, an egg yolk "
    "and the seasoning off the heat until the broth becomes a silky, "
    "glossy sauce clinging to every strand."
)


def main() -> None:
    assert 0 < len(ENTRY) <= 180
    assert "\n" not in ENTRY
    print(ENTRY)


if __name__ == "__main__":
    main()
