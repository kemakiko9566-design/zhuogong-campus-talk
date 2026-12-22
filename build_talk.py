"""Pack the six-minute presentation and its artwork into one offline file.

Default build downsizes camera photos to 2200 px and re-encodes them as JPEG/WebP
so the offline HTML stays small enough to share. Use --raw for full-resolution artwork.
"""
import argparse
import base64
import io
import re
import sys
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
MAX_EDGE = 2200
PHOTO_QUALITY = 85
ALPHA_QUALITY = 88


def encode(raw, mime="png", compact=True):
    if compact:
        try:
            from PIL import Image, ImageOps
        except ImportError:
            print("Pillow not installed; embedding uncompressed artwork", file=sys.stderr)
        else:
            with Image.open(io.BytesIO(raw)) as src:
                im = ImageOps.exif_transpose(src)
                if max(im.size) > MAX_EDGE:
                    im.thumbnail((MAX_EDGE, MAX_EDGE), Image.Resampling.LANCZOS)
                buf = io.BytesIO()
                if im.mode in ("RGBA", "LA") or "transparency" in im.info:
                    im.save(buf, "WEBP", quality=ALPHA_QUALITY, method=6)
                    mime = "webp"
                else:
                    im.convert("RGB").save(buf, "JPEG", quality=PHOTO_QUALITY,
                                           optimize=True, progressive=True, subsampling=2)
                    mime = "jpeg"
                raw = buf.getvalue()
    return f"data:image/{mime};base64,{base64.b64encode(raw).decode('ascii')}"


def build(source, dest, compact=True):
    template = ROOT / "talk.template.html"
    if dest.resolve() in (source.resolve(), template.resolve()):
        raise ValueError("Keep the original artwork and template")
    original = source.read_text(encoding="utf8")
    images = {}
    for name, selector in (("lineup", ".lineup{position:relative;isolation:isolate"),
                           ("desk", "#tabletop,#memoryCard,#tabletop .grain"),
                           ("frog", '<img class="mascot"')):
        prefix = "data:image/png;base64,"
        start = original.index(prefix, original.index(selector))
        end = original.index(original[start - 1], start)
        images[name] = encode(base64.b64decode(original[start + len(prefix):end]), compact=compact)
    for name, path in FILES.items():
        mime = "png" if path.endswith(".png") else "jpeg"
        images[name] = encode((ASSETS / path).read_bytes(), mime, compact=compact)
    html = re.sub(r"@asset:([a-z]+)@", lambda m: images[m[1]], template.read_text(encoding="utf8"))
    dest.write_bytes(html.encode("utf8"))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", nargs="?", type=Path, default=ROOT / "index.html")
    parser.add_argument("dest", nargs="?", type=Path, default=ROOT / "talk.html")
    parser.add_argument("--raw", action="store_true", help="embed full-resolution originals")
    args = parser.parse_args()
    build(args.source, args.dest, compact=not args.raw)
