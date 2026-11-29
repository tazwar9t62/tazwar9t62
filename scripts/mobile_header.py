"""Reflow the editable workbench.svg illustration for a narrow GitHub profile.

Run with Python 3 after editing the desktop header. Both published images are
self-contained so GitHub can serve them as ordinary images.
"""

from pathlib import Path
from xml.etree import ElementTree as ET

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ET.register_namespace("", "http://www.w3.org/2000/svg")
parser = ET.XMLParser(target=ET.TreeBuilder(insert_comments=True))
tree = ET.parse(ASSETS / "workbench.svg", parser=parser)
root = tree.getroot()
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

mobile = ET.tostring(root, encoding="unicode")
(ASSETS / "workbench-mobile.svg").write_text(mobile + "\n", encoding="utf-8")
