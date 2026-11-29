"""Rotate the first skill card in the README table for the current day in Japan."""

import argparse
from datetime import date, datetime
from pathlib import Path
import re
from zoneinfo import ZoneInfo


START = "<!-- skills-carousel:start -->"
END = "<!-- skills-carousel:end -->"
SUNDAY_FIRST = ("agents", "retrieval", "delivery", "data", "web", "mobile", "operations")
CARD = re.compile(
    r"^[ \t]*<!-- card:(?P<id>[a-z0-9]+(?:-[a-z0-9]+)*) -->[ \t]*\r?\n"
    r"[ \t]*<td(?:\s+[^>]*)?>.*?</td>[ \t]*(?=\r?$)",
    re.MULTILINE | re.DOTALL,
)


def feature_panel(readme, day, requested):
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("Expected one pair of skills-carousel markers")
    before, _, remaining = readme.partition(START)
    region, closing, after = remaining.partition(END)
    if not closing:
        raise ValueError("The skills-carousel markers are out of order")

    cards = list(CARD.finditer(region))
    markers = re.findall(r"^[ \t]*<!-- card:", region, re.MULTILINE)
    cells = re.findall(r"<td(?=\s|>)", region)
    if not cards or len(cards) != len(markers) or len(cards) != len(cells) or CARD.sub("", region).strip():
        raise ValueError("Each skill card needs its own marker and complete <td> cell")
    ids = sorted(card["id"] for card in cards)
    if len(set(ids)) != len(cards):
        raise ValueError("Each panel must have a unique card ID")
    schedule = [card_id for card_id in SUNDAY_FIRST if card_id in ids]
    schedule.extend(sorted(set(ids).difference(SUNDAY_FIRST)))
    # Sunday has ordinal 0 modulo 7. Additional panels still get one turn each.
    selected = requested or schedule[day.toordinal() % len(schedule)]
    if selected not in ids:
        raise ValueError(f"Unknown card {selected!r}. Choose from {', '.join(ids)}")

    # Rotate whole cells, keeping the authored sequence and the whitespace between slots.
    index = next(i for i, card in enumerate(cards) if card["id"] == selected)
    ordered = cards[index:] + cards[:index]
    parts = [before, START]
    end = 0
    for slot, card in zip(cards, ordered):
        parts.extend((region[end:slot.start()], card[0]))
        end = slot.end()
    parts.extend((region[end:], END, after))
    return selected, "".join(parts)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--readme", type=Path, default=Path(__file__).resolve().parents[1] / "README.md")
    select = parser.add_mutually_exclusive_group()
    select.add_argument("--date", type=date.fromisoformat, help="Japan calendar date (YYYY-MM-DD)")
    select.add_argument("--card", help="Feature this card ID instead of the scheduled one")
    args = parser.parse_args()
    day = args.date or datetime.now(ZoneInfo("Asia/Tokyo")).date()
    original = args.readme.read_bytes().decode("utf-8")
    try:
        selected, updated = feature_panel(original, day, args.card)
    except ValueError as error:
        parser.exit(1, f"{error}\n")
    if updated != original:
        args.readme.write_bytes(updated.encode("utf-8"))
    print(f"Featured skill panel: {selected}")
