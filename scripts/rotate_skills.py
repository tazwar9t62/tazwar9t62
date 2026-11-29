"""Feature one of the README's Markdown skill panels for the current day in Japan."""

import argparse
from datetime import date, datetime
from pathlib import Path
import re
from zoneinfo import ZoneInfo


START = "<!-- skills-carousel:start -->"
END = "<!-- skills-carousel:end -->"
SUNDAY_FIRST = ("agents", "retrieval", "delivery", "data", "web", "mobile", "operations")
CARD = re.compile(
    r"^<!-- card:(?P<id>[a-z0-9]+(?:-[a-z0-9]+)*) -->[ \t]*\r?\n"
    r"(?P<tag><details(?:[ \t]+[^>\r\n]*)?>)"
    r".*?^</details>[ \t]*(?=\r?$)",
    re.MULTILINE | re.DOTALL,
)
ATTRIBUTE = re.compile(r"""[ \t]+([^\s=>]+)(?:[ \t]*=[ \t]*(?:"[^"]*"|'[^']*'|[^\s>]+))?""")


def feature_panel(readme, day, requested):
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError("Expected one pair of skills-carousel markers")
    before, _, remaining = readme.partition(START)
    region, closing, after = remaining.partition(END)
    if not closing:
        raise ValueError("The skills-carousel markers are out of order")

    cards = list(CARD.finditer(region))
    markers = re.findall(r"^<!-- card:", region, re.MULTILINE)
    if not cards or len(cards) != len(markers) or CARD.sub("", region).strip():
        raise ValueError("Each panel needs its own card marker and complete <details> block")
    ids = sorted(card["id"] for card in cards)
    if len(set(ids)) != len(cards):
        raise ValueError("Each panel must have a unique card ID")
    schedule = [card_id for card_id in SUNDAY_FIRST if card_id in ids]
    schedule.extend(sorted(set(ids).difference(SUNDAY_FIRST)))
    # Sunday has ordinal 0 modulo 7. Additional panels still get one turn each.
    selected = requested or schedule[day.toordinal() % len(schedule)]
    if selected not in ids:
        raise ValueError(f"Unknown card {selected!r}. Choose from {', '.join(ids)}")

    # Keep the authored circular sequence so each panel's previous/next links stay valid.
    index = next(i for i, card in enumerate(cards) if card["id"] == selected)
    ordered = cards[index:] + cards[:index]
    parts = [before, START]
    end = 0
    for slot, card in zip(cards, ordered):
        tag = card["tag"]
        if card["id"] == selected:
            if not any(attr[1].lower() == "open" for attr in ATTRIBUTE.finditer(tag)):
                tag = tag[:-1] + " open>"
        else:
            tag = ATTRIBUTE.sub(lambda attr: "" if attr[1].lower() == "open" else attr[0], tag)
        parts.extend((region[end:slot.start()], card[0].replace(card["tag"], tag, 1)))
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
