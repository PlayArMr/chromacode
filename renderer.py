
import string
import math
from PIL import Image, ImageDraw

# Chromacode colour palette
RGB = {
    0: (255, 255, 255),  # White
    1: (255, 0, 0),      # Red
    2: (0, 255, 0),      # Green
    3: (0, 0, 255),     # Blue
    4: (0, 255, 255),   # Cyan
    5: (255, 0, 255),   # Magenta
    6: (255, 255, 0),   # Yellow
    7: (0, 0, 0)        # Black
}

def build_table():
    table = {}

    for i, ch in enumerate(string.digits):
        table[ch] = (0, i // 7, i % 7)

    for lead, chars in (
        (4, string.ascii_uppercase),
        (5, string.ascii_lowercase),
        (6, string.punctuation)
    ):
        for i, ch in enumerate(chars):
            n = i + 1
            table[ch] = (lead, n // 7, n % 7)

    table[" "] = (6, 0, 0)

    return table


def generate_png(text, filename="chromacode.png"):

    TABLE = build_table()

    # Pixel dimensions of one terminal cell
    CELL_W = 32
    CELL_H = 32

    PAD = (3, 3, 3)

    # Encode characters
    chars = [
        TABLE.get(ch, TABLE["?"])
        for ch in text
    ]

    n = len(chars)

    # Original square-grid calculation
    cpr = 1

    while math.ceil(n / cpr) > 4 * cpr - 1:
        cpr += 1

    width = 4 * cpr - 1
    height = width

    # Fill unused positions
    while len(chars) < cpr * height:
        chars.append(PAD)

    # Construct the grid
    rows = []

    for r in range(height):
        row = []

        for code in chars[r * cpr:(r + 1) * cpr]:

            if row:
                row.append(7)

            row.extend(code)

        rows.append(row)

    # Create image with black frame
    img_width = (width + 2) * CELL_W
    img_height = (height + 2) * CELL_H

    img = Image.new(
        "RGB",
        (img_width, img_height),
        RGB[7]
    )

    draw = ImageDraw.Draw(img)

    # Draw individual colour cells
    for y, row in enumerate(rows):

        for x, code in enumerate(row):

            color = RGB[code]

            x1 = (x + 1) * CELL_W
            y1 = (y + 1) * CELL_H

            draw.rectangle(
                [
                    x1,
                    y1,
                    x1 + CELL_W - 1,
                    y1 + CELL_H - 1
                ],
                fill=color
            )

    img.save(filename)

    print(f"Chromacode generated: {filename}")
    print(f"Grid dimensions: {width} x {height}")


if __name__ == "__main__":

    text = input("Enter text to encode: ")

    generate_png(text)
