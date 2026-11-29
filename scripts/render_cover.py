"""Generate the compact and motion-free editions from assets/cover.svg."""
import argparse
from copy import deepcopy
from pathlib import Path
from xml.etree import ElementTree as ET

ET.register_namespace("", "http://www.w3.org/2000/svg")


def element(root, name):
    node = root.find(f".//*[@id='{name}']")
    if node is None:
        raise ValueError(f"Cover element missing: {name}")
    return node


def write(root, path, static=False):
    if static:
        root = deepcopy(root)
        element(root, "motion").text = ""
    path.write_bytes(ET.tostring(root, encoding="utf-8") + b"\n")


def render(assets):
    parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
    cover = ET.parse(assets / "cover.svg", parser).getroot()
    write(cover, assets / "cover-still.svg", static=True)
    cover.attrib.update(width="440", height="218", viewBox="0 0 440 218")
    layout = {
        "signature": {"x": "15", "y": "119", "font-size": "84"},
        "emblem": {"transform": "translate(277 37) scale(.48)"},
        "rule": {"d": "M18 150H422"},
        "role": {"x": "18", "y": "189", "font-size": "25"},
        "location": {"x": "422", "y": "188", "font-size": "22"},
    }
    for name, attributes in layout.items():
        element(cover, name).attrib.update(attributes)
    write(cover, assets / "cover-mobile.svg")
    write(cover, assets / "cover-mobile-still.svg", static=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("assets", nargs="?", type=Path, default=Path(__file__).resolve().parents[1] / "assets")
    render(parser.parse_args().assets)
