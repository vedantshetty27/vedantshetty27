"""Build the profile graphics. Lettering is outlined, so readers need no font.

Usage: python scripts/build_graphics.py path/to/Archivo.ttf
Needs fonttools and the variable Archivo font from Google Fonts (OFL).
"""

import sys
from pathlib import Path

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

OUTPUT = Path(__file__).resolve().parents[1] / "assets" / "banners"

# The violet bytes, read left to right and top to bottom, spell MESSAGE.
CROWN = """
................
.......##.......
.......##.......
......####......
#.....####.....#
##...######...##
###..######..###
################
#######..#######
######....######
.#####....#####.
.######..######.
.##############.
................
..############..
................
""".split()
MESSAGE = (
    "You found it. I'm Vedant Shetty, alias m0n4rch. I investigate, I build "
    "defences, and I teach CTF. linkedin.com/in/vedantshetty"
)
FILLER = (
    "Cybersecurity. Digital forensics. Software engineering. "
    "Security research and the infrastructure that makes defensive work repeatable. "
)
RECORDS = [
    ("Won", "Cyberstorm CTF", "SIES Graduate School of Technology"),
    ("Mentored", "Chakravyuha CTF", "Lokmanya Tilak College of Engineering"),
    ("Taught", "Introduction to CTF", "Lokmanya Tilak College of Engineering"),
]
MONO = "ui-monospace, SFMono-Regular, Consolas, Liberation Mono, monospace"


class Lettering:
    def __init__(self, path: str, weight: int, width: int):
        self.font = instantiateVariableFont(TTFont(path), {"wght": weight, "wdth": width})
        self.glyphs = self.font.getGlyphSet()
        self.cmap = self.font.getBestCmap()

    def draw(self, text: str, x: float, y: float, size: float, fill: str) -> str:
        scale = size / self.font["head"].unitsPerEm
        pen = SVGPathPen(self.glyphs, ntos=lambda value: f"{value:.1f}".rstrip("0").rstrip("."))
        for character in text:
            glyph = self.glyphs[self.cmap[ord(character)]]
            glyph.draw(TransformPen(pen, (scale, 0, 0, -scale, x, y)))
            x += glyph.width * scale
        return f'  <path fill="{fill}" d="{pen.getCommands()}"/>\n'


def hex_dump(left: float, top: float) -> str:
    """Draw 16 bytes per row, with the crown cells carrying MESSAGE."""
    crown_bytes, filler_bytes = iter(MESSAGE.encode()), iter((FILLER * 4).encode())
    cells, plain, marked = [], [], []
    for row, line in enumerate(CROWN):
        y = top + row * 21
        for column, cell in enumerate(line):
            x = left + column * 26
            if cell == "#":
                cells.append(f"M{x} {y}h26v21h-26Z")
                marked.append(f'<text x="{x + 13}" y="{y + 15}">{next(crown_bytes):02x}</text>')
            else:
                plain.append(f'<text x="{x + 13}" y="{y + 15}">{next(filler_bytes):02x}</text>')
    return (
        f'  <path fill="#6D28D9" d="{"".join(cells)}"/>\n'
        f'  <g font-family="{MONO}" font-size="14" text-anchor="middle">\n'
        f'    <g fill="#6F7690">{"".join(plain)}</g>\n'
        f'    <g fill="#FFFFFF">{"".join(marked)}</g>\n'
        "  </g>\n"
    )


def svg(width: int, height: int, title: str, background: str, body: str) -> str:
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="title">\n'
        f'  <title id="title">{title}</title>\n'
        f'  <rect width="{width}" height="{height}" rx="12" fill="{background}"/>\n{body}</svg>\n'
    )


def main() -> None:
    display = Lettering(sys.argv[1], 800, 112)
    text = Lettering(sys.argv[1], 500, 100)
    crown_size = "".join(CROWN).count("#")
    assert len(MESSAGE) == crown_size, f"MESSAGE is {len(MESSAGE)} bytes, crown is {crown_size}"

    silver, muted = "#F1F5F9", "#B4BCD0"
    files = {
        "header": svg(880, 384, "Vedant Shetty", "#0B0D14", (
            display.draw("Vedant", 40, 148, 88, silver)
            + display.draw("Shetty", 40, 232, 88, silver)
            + text.draw("Security research, forensics,", 43, 284, 24, muted)
            + text.draw("and engineering", 43, 314, 24, muted)
            + hex_dump(440, 24)
        )),
        "header-mobile": svg(440, 560, "Vedant Shetty", "#0B0D14", (
            display.draw("Vedant", 20, 86, 88, silver)
            + display.draw("Shetty", 20, 164, 88, silver)
            + text.draw("Security, forensics, and engineering", 22, 202, 24, muted)
            + hex_dump(12, 216)
        )),
    }
    wide = narrow = ""
    for index, (verb, event, place) in enumerate(RECORDS):
        x, y = (40, 296, 612)[index], 78 + index * 148
        wide += display.draw(verb, x, 98, 50, "#FFFFFF")
        wide += text.draw(event, x + 1, 142, 24, "#FFFFFF")
        wide += text.draw(place, x + 1, 168, 13.5, "#E4D9FB")
        narrow += display.draw(verb, 24, y, 60, "#FFFFFF")
        narrow += text.draw(event, 26, y + 36, 27, "#FFFFFF")
        narrow += text.draw(place, 26, y + 62, 19, "#E4D9FB")
    title = "Won Cyberstorm CTF, mentored Chakravyuha CTF, taught Introduction to CTF"
    files["record"] = svg(880, 204, title, "#6D28D9", wide)
    files["record-mobile"] = svg(440, 464, title, "#6D28D9", narrow)
    for name, content in files.items():
        (OUTPUT / f"{name}.svg").write_text(content, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
