"""Generate mobile and reduced-motion variants from the editable workbench.svg."""

from copy import deepcopy
from pathlib import Path
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ET.register_namespace("", "http://www.w3.org/2000/svg")
parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
tree = ET.parse(ASSETS / "workbench.svg", parser=parser)
root = tree.getroot()


def write_svg(element, filename):
    svg_text = ET.tostring(element, encoding="unicode")
    (ASSETS / filename).write_text(svg_text + "\n", encoding="utf-8")


def write_still(element, filename):
    still = deepcopy(element)
    motion = still.find(".//*[@id='workbench-motion']")
    if motion is None:
        raise ValueError("The header has no workbench-motion stylesheet")
    motion.text = ""
    write_svg(still, filename)


write_still(root, "workbench-still.svg")
root.attrib.update(width="512", height="552", viewBox="0 0 512 552")

layout = {
    "place": {"transform": "translate(26 23) scale(.9)"},
    "signature": {"transform": "translate(23 120)", "font-size": "68"},
    "position": {"x": "27", "y": "159", "font-size": "25"},
    "desk": {"transform": "translate(6 180) scale(.92)"},
    "caption": {"transform": "translate(348 200) scale(.94)"},
}
for element_id, attributes in layout.items():
    element = root.find(f".//*[@id='{element_id}']")
    if element is None:
        raise ValueError(f"Missing header element {element_id}")
    element.attrib.update(attributes)

# Join the two lines with a normal word space at the narrower type size.
signature = root.find(".//*[@id='signature']")
first_name, last_name = signature
first_name.text = f"{first_name.text} {last_name.text}"
signature.remove(last_name)

write_svg(root, "workbench-mobile.svg")
write_still(root, "workbench-mobile-still.svg")
