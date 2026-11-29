"""Draw the desktop and mobile editions of the skills board using only the standard library."""

from pathlib import Path
from xml.sax.saxutils import escape

ASSETS = Path(__file__).resolve().parents[1] / "assets"

# The two page sizes share the same lettering and hardware.
MODULES = {
    "web": ("Web interfaces", [
        "React · Next.js · TypeScript", "Tailwind CSS", "TanStack Query · Zustand",
    ]),
    "server": ("Backend & data", [
        "Node.js · NestJS · Go · Hono", "PostgreSQL · REST APIs",
    ]),
    "mobile": ("Mobile", ["React Native · Flutter · SwiftUI"]),
    "delivery": ("Cloud & delivery", [
        "AWS · Cloudflare Workers", "Supabase · Docker", "GitHub Actions",
    ]),
    "quality": ("Tests & monitoring", [
        "Playwright · Storybook", "Sentry · Grafana",
    ]),
}

ICONS = {
    "web": '<rect x="1" y="3" width="22" height="18" rx="2"/><path d="M1 8h22m-18-2.5h1m2 0h1"/>',
    "server": '<ellipse cx="12" cy="5.5" rx="10" ry="3.5"/><path d="M2 5.5v12c0 5 20 5 20 0v-12M2 11.5c0 5 20 5 20 0"/>',
    "mobile": '<rect x="5" y="1" width="14" height="22" rx="2.8"/><path d="M10 4h4m-3 16h2"/>',
    "delivery": '<path d="M6 19c-7 0-7-10 0-10 2-9 14-8 14 1 6 1 5 9-1 9Z"/>',
    "quality": '<rect x="1" y="2.5" width="22" height="19" rx="2"/><path d="M3 13h4l2-5 4 9 3-7 2 3h3"/>',
}

STYLE = """
  <style>
    text {font-family:Arial,Helvetica,sans-serif;fill:#153c34}
    .label {font-weight:700;letter-spacing:-.025em}
    .parts {fill:#1e4439}
    .core-title {font-weight:750;letter-spacing:-.05em}
    .core-terms {font-weight:600;letter-spacing:-.025em}
  </style>"""


def text(x, y, value, size, style):
    return f'<text x="{x}" y="{y}" font-size="{size}" class="{style}">{escape(value)}</text>'


def panel_contour(width, height, corner):
    return f"M{corner} 0H{width}V{height - corner}L{width - corner} {height}H0V{corner}Z"


def screw(x, y):
    return (f'<g transform="translate({x} {y})" stroke="#153e35">'
            '<circle r="5.6" fill="#b5b28b" stroke-width="1.3"/>'
            '<path d="m-2.3 2.3 4.6-4.6" stroke-width="1.6"/></g>')


def via(x, y):
    return f'<circle cx="{x}" cy="{y}" r="3.1" fill="#d1b675" stroke="#245346" stroke-width="1.25"/>'


def trace(path):
    return f'<path d="{path}" fill="none" stroke="#91ad87" stroke-width="1.8" stroke-linejoin="round"/>'


def module(name, x, y, width, height, compact):
    title, rows = MODULES[name]
    header_size, type_size = (18, 15.5) if compact else (23, 18)
    icon_scale, left = (0.82, 15) if compact else (0.98, 17)
    title_y = 23 if compact else 33
    row_top = title_y + (25 if compact else 34)
    row_step = 19 if compact else 24
    outline = panel_contour(width, height, 8)
    pieces = [
        f'<g id="module-{name}" transform="translate({x} {y})">',
        f'<path d="{outline}" transform="translate(0 3)" fill="#173c30"/>',
        f'<path d="{outline}" fill="#c8d8b9" stroke="#163f34" stroke-width="2"/>',
        f'<path d="M9 2H{width-3}" stroke="#e5e8c7" stroke-width="1.5"/>',
        f'<g transform="translate({left} {title_y - 17 * icon_scale}) scale({icon_scale})" fill="none" stroke="#396449" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round">{ICONS[name]}</g>',
        text(left+30*icon_scale, title_y, title, header_size, "label"),
    ]
    for i, row in enumerate(rows):
        pieces.append(text(left, row_top + row_step*i, row, type_size, "parts"))
    pieces.append('</g>')
    return '\n'.join(pieces)


def processor(x, y, width, height, compact):
    """The socket, metal pins, top notches and etched die make one central package."""
    pitch, pin = (13, 5) if compact else (16, 7)
    outline = panel_contour(width, height, 13)
    pieces = [
        f'<g id="processor" transform="translate({x} {y})">',
        f'<path d="{outline}" transform="translate(0 4)" fill="#112f28" stroke="#143c32" stroke-width="6"/>',
        '<g fill="#d9be7d" stroke="#1c4736" stroke-width="1.2">',
    ]
    for offset in range(20, int(width)-15, pitch):
        for py in (-6, height-1):
            pieces.append(f'<rect x="{offset}" y="{py}" width="{pin}" height="7" rx="1.3"/>')
    for offset in range(20, int(height)-14, pitch):
        for px in (-6, width-1):
            pieces.append(f'<rect x="{px}" y="{offset}" width="7" height="{pin}" rx="1.3"/>')
    pieces += [
        '</g>',
        f'<path d="{outline}" fill="#f2ba65" stroke="#183c30" stroke-width="2.7"/>',
        f'<path d="M6 14l8-8h{width-25}" fill="none" stroke="#ffe1a0" stroke-width="2"/>',
    ]
    left = 18 if compact else 23
    label_y, title_size = (37, 28) if compact else (64, 39)
    row_y, row_gap, row_size = (67, 23, 17) if compact else (105, 35, 25)
    pieces.append(text(left, label_y, "AI engineering", title_size, "core-title"))
    for i, row in enumerate(("Agent harnesses", "Agentic workflows", "RAG · Tool calls")):
        pieces.append(text(left, row_y+i*row_gap, row, row_size, "core-terms"))

    # A tiny exposed die in the corner of the processor lid.
    die_scale = .68 if compact else .88
    pieces += [
        f'<g transform="translate({width - (38 if compact else 50)} {15 if compact else 18}) scale({die_scale})" stroke="#84502c" fill="none" stroke-width="1.5">',
        '<rect x="4" y="4" width="23" height="23" rx="2"/><rect x="10" y="10" width="11" height="11" rx="1"/>',
        '<path d="M8 4V0m7 4V0m7 4V0M8 27v4m7-4v4m7-4v4M4 8H0m4 7H0m4 7H0m27-14h4m-4 7h4m-4 7h4"/></g>',
        f'<path d="M{left} {height - (32 if compact else 45)}H{width-left}" stroke="#b58245" stroke-width="1.3"/>',
        text(left, height-15, "Claude Code · OpenAI Codex", 16 if compact else 20, "parts"),
        '</g>',
    ]
    return '\n'.join(pieces)


def board(width, height):
    outer = panel_contour(width-16, height-21, 12)
    return '\n'.join([
        '<defs>',
        '<pattern id="substrate" width="6" height="6" patternUnits="userSpaceOnUse"><circle cx="1.5" cy="1.5" r=".62" fill="#d1d8a1" opacity=".27"/></pattern>',
        '</defs>',
        f'<g transform="translate(8 8)"><path d="{outer}" transform="translate(0 4)" fill="#a9a885" stroke="#173f34" stroke-width="2.3"/>',
        f'<path d="{outer}" fill="#4d7964" stroke="#173f34" stroke-width="2.5"/>',
        f'<path d="{outer}" fill="url(#substrate)"/></g>',
        screw(23,23), screw(width-23,23), screw(23,height-28), screw(width-23,height-28),
    ])


def traces(compact):
    if compact:
        paths = [
            "M22 53v87l7 7v54l-10 10v424l8 8v58",
            "M22 206h12m-15 113h15m-15 99h15m-15 79h15m-15 112h15",
            "M338 60v112l-8 8v21l10 10v475",
            "M327 325h13m-13 99h13m-13 79h13m-13 111h13",
        ]
        points = [(22,53),(27,701),(340,686),(338,60)]
    else:
        paths = [
            "M282 89h22l24 24h33m-80-12h17l24 24h40m-75-12h8l24 24h38",
            "M282 270h23l22-22h34m-74 34h23l22-22h29m-78 34h32l22-22h24",
            "M718 89h-22l-24 24h-33m80-12h-17l-24 24h-40m75-12h-8l-24 24h-38",
            "M718 270h-23l-22-22h-34m74 34h-23l-22-22h-29m78 34h-32l-22-22h-24",
            "M454 304v30l12 12v49m-1-91v24l13 13v54m-2-91v19l14 14v58",
            "M162 346v31l26 26h117l19 19h39m-189-76v25l24 24h112l16 16h29",
            "M841 339v32l-32 32h-94l-17 17h-47m179-80v26l-28 28h-93l-17 17h-38",
            "M39 187h137l26 26h49m-209-19h129l26 26h36",
            "M960 187H823l-26 26h-48m208-19H828l-26 26h-36",
            "M45 397h67l28 28h83m733-28h-66l-28 28h-83",
        ]
        points = [(39,187),(42,194),(961,187),(957,194),(251,213),(233,220),(749,213),(766,220),(45,397),(223,425),(956,397),(779,425)]
    return '\n'.join([trace(p) for p in paths] + [via(x,y) for x,y in points])


def draw(compact=False):
    width, height = (360,721) if compact else (1000,474)
    if compact:
        slots = [
            ("web",33,202,294,99), ("server",33,315,294,81), ("mobile",33,410,294,63),
            ("delivery",33,488,294,99), ("quality",33,602,294,81),
        ]
        cpu = (33,28,294,154)
    else:
        slots = [
            ("web",39,43,269,132), ("server",39,229,269,120),
            ("delivery",692,43,269,132), ("quality",692,229,269,120), ("mobile",323,370,354,78),
        ]
        cpu = (338,62,324,253)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Software engineering skills board</title>',
        '<desc id="desc">An amber AI processor connects to modules for web, backend, mobile, cloud, testing and monitoring.</desc>',
        STYLE, board(width,height), traces(compact),
    ]
    parts.extend(module(*slot, compact=compact) for slot in slots)
    parts += [processor(*cpu, compact=compact), '</svg>']
    filename = "skills-mobile.svg" if compact else "skills.svg"
    (ASSETS / filename).write_text('\n'.join(parts)+'\n', encoding="utf-8")


if __name__ == "__main__":
    draw()
    draw(compact=True)
