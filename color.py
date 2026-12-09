from colorama import Fore , Back , Style
import string
import math

def build_table():
    table = {}
    for i, ch in enumerate(string.digits):
        table[ch] = (0, i // 7, i % 7)
    for lead, chars in ((4, string.ascii_uppercase),
                        (5, string.ascii_lowercase),
                        (6, string.punctuation)):
        for i, ch in enumerate(chars):
            n = i + 1
            table[ch] = (lead, n // 7, n % 7)
    # NOT in the spreadsheet; picked from unused codes. Change freely.
    table[" "] = (6, 0, 0)
    return table
 
 
def main():
    TABLE = build_table()
    RGB = {
        0: (255, 255, 255),  # white
        1: (255, 0, 0),      # red
        2: (0, 255, 0),      # green
        3: (0, 0, 255),      # blue
        4: (0, 255, 255),    # cyan
        5: (255, 0, 255),    # magenta
        6: (255, 255, 0),    # yellow
        7: (0, 0, 0),        # black
    }

    ANSI = {
        0: Back.WHITE, 1: Back.RED, 2: Back.GREEN, 3: Back.BLUE,
        4: Back.CYAN, 5: Back.MAGENTA, 6: Back.YELLOW, 7: Back.BLACK,
    }

    text = input("Enter String of Text to convert to Chromacode:")
    PAD = (0, 7, 0)    # filler character for unused slots

    # one 3-tuple per character, unknown characters become '?'
    chars = [TABLE.get(ch, TABLE["?"]) for ch in text]
    n = len(chars)

    # smallest chars-per-row where the characters fit in a square grid
    cpr = 1
    while math.ceil(n / cpr) > 4 * cpr - 1:
        cpr += 1
    width = 4 * cpr - 1      # cells across (includes separators)
    height = width           # cells down: square

    # fill every unused slot with filler characters
    while len(chars) < cpr * height:
        chars.append(PAD)

    # build the grid: 3 colored cells, then a black (7) separator
    rows = []
    for r in range(height):
        row = []
        for code in chars[r * cpr:(r + 1) * cpr]:
            if row:
                row.append(7)        # separator between characters
            row.extend(code)
        rows.append(row)

    # print with a black frame
    border = ANSI[7] + "  " * (width + 2) + Style.RESET_ALL
    print(border)
    for row in rows:
        line = ANSI[7] + "  "
        for c in row:
            line += ANSI[c] + "  "
        line += ANSI[7] + "  "
        print(line + Style.RESET_ALL)
    print(border)

if __name__ == "__main__":
    main()