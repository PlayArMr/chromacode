import string
import math
from pathlib import Path
from PIL import Image, ImageDraw

# Chromacode colour palette
RGB = {
    0: (255, 255, 255),  # White
    1: (255, 0, 0),      # Red
    2: (0, 255, 0),      # Green
    3: (0, 0, 255),      # Blue
    4: (0, 255, 255),    # Cyan
    5: (255, 0, 255),    # Magenta
    6: (255, 255, 0),    # Yellow
    7: (0, 0, 0),        # Black (separator / padding)
}

CELL_W = 32
CELL_H = 32
PAD = (0, 7, 0)  # not in the table, so the decoder can tell it's padding
DEFAULT_OUTPUT = Path(__file__).resolve().parents[2] / "output" / "rendered" / "chromacode.png"

# The 95 printable ASCII characters (space through ~), same as the table
PRINTABLE = [chr(i) for i in range(32, 127)]


def build_table():
    table = {}

    for i, ch in enumerate(string.digits):
        table[ch] = (0, i // 7, i % 7)

    for lead, chars in (
        (4, string.ascii_uppercase),
        (5, string.ascii_lowercase),
        (6, string.punctuation),
    ):
        for i, ch in enumerate(chars):
            n = i + 1
            table[ch] = (lead, n // 7, n % 7)

    table[" "] = (6, 0, 0)

    return table


TABLE = build_table()


def sanitize(text):
    """Replace anything the table can't encode with '?' BEFORE checksumming."""
    return "".join(ch if ch in TABLE else "?" for ch in text)


def checksum_char(text):
    """Position-weighted checksum, returned as one printable character."""
    total = sum((i + 1) * ord(c) for i, c in enumerate(text))
    return PRINTABLE[total % 95]


def add_checksum(text):
    return text + checksum_char(text)


def generate_png(text, filename=DEFAULT_OUTPUT):
    text = sanitize(text)
    text = add_checksum(text)


    chars = [TABLE[ch] for ch in text]
    n = len(chars)

    # Smallest square grid that fits: width = 4 * cpr - 1
    # (cpr characters per row, 3 cells each, plus cpr - 1 black separators)
    cpr = 1
    while math.ceil(n / cpr) > 4 * cpr - 1:
        cpr += 1

    width = 4 * cpr - 1
    height = width

    # Fill unused positions with padding
    while len(chars) < cpr * height:
        chars.append(PAD)

    # Build the grid of colour codes
    rows = []
    for r in range(height):
        row = []
        for code in chars[r * cpr:(r + 1) * cpr]:
            if row:
                row.append(7)  # black separator between characters
            row.extend(code)
        rows.append(row)

    # Image with a black frame (1 cell thick)
    img = Image.new("RGB", ((width + 2) * CELL_W, (height + 2) * CELL_H), RGB[7])
    draw = ImageDraw.Draw(img)

    for y, row in enumerate(rows):
        for x, code in enumerate(row):
            x1 = (x + 1) * CELL_W
            y1 = (y + 1) * CELL_H
            draw.rectangle(
                [x1, y1, x1 + CELL_W - 1, y1 + CELL_H - 1],
                fill=RGB[code],
            )

    output_path = Path(filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    img.save(output_path)

    txt = "\n".join(" ".join("WRGBCMY."[c] for c in row) for row in rows)
    output_path.with_suffix(".txt").write_text(txt + "\n")

    print(f"Chromacode generated: {output_path}")
    print(f"Grid dimensions: {width} x {height}")


if __name__ == "__main__":
    text = input("Enter text to encode: ")
    generate_png(text)