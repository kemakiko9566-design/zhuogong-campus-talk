"""Pack the six-minute presentation and its original artwork into one offline file."""
import argparse
import base64
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
ASSETS = ROOT / "assets"
FILES = {
    "portrait": "frog-photographer.png",
    "poses": "frog-poses.png",
    "seminar": "seminar-2025.jpg",
    "robot": "campus/SDIM2622_(1).JPG",
    "competition": "campus/SDIM2931.JPG",
    "design": "campus/SDIM2906.JPG",
    "team": "campus/SDIM2608.JPG",
    "photo": "campus/SDIM2410.JPG",
    "evaluation": "campus/SDIM1835_(2).JPG",
}


def build(source, dest):
    template = ROOT / "talk.template.html"
    if dest.resolve() in (source.resolve(), template.resolve()):
        raise ValueError("Keep the original artwork and template")
    original = source.read_text(encoding="utf8")
    images = {}
    for name, selector in (("lineup", ".lineup{position:relative;isolation:isolate"),
                           ("desk", "#tabletop,#memoryCard,#tabletop .grain"),
                           ("frog", '<img class="mascot"')):
        start = original.index("data:image/png;base64,", original.index(selector))
        images[name] = original[start:original.index(original[start-1], start)]
    for name, path in FILES.items():
        mime = "png" if path.endswith(".png") else "jpeg"
        data = base64.b64encode((ASSETS / path).read_bytes()).decode("ascii")
        images[name] = f"data:image/{mime};base64,{data}"
    html = re.sub(r"@asset:([a-z]+)@", lambda m: images[m[1]], template.read_text(encoding="utf8"))
    dest.write_bytes(html.encode("utf8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=ROOT / "index.html")
    parser.add_argument("dest", nargs="?", type=Path, default=ROOT / "talk.html")
    args = parser.parse_args()
    build(args.source, args.dest)
