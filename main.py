"""One loading screen tip for real life: the muted family group chat."""

from pathlib import Path


def build_tip() -> str:
    setup = "Tip: Mute the family group chat for a year"
    turn = "then open it like a hero"
    payoff = "4,812 unread messages will still only say good morning, dear"
    return f"{setup}, {turn}; {payoff}."


def check_caps(tip: str) -> None:
    assert tip.strip(), "tip must not be empty"
    assert 1 <= len(tip) <= 160, f"character cap exceeded: {len(tip)}"
    assert len(tip.split()) <= 25, f"word cap exceeded: {len(tip.split())}"
    assert tip.endswith("."), "tip must be a single finished sentence"
    assert tip.count(".") == 1, "tip must stay one sentence"


def write_tip(tip: str) -> Path:
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(tip, encoding="utf-8")
        return primary
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(tip, encoding="utf-8")
        return fallback


def main() -> None:
    tip = build_tip()
    check_caps(tip)
    write_tip(tip)
    print(tip)


if __name__ == "__main__":
    main()
