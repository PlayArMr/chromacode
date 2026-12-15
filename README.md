# Chromacode
<img width="544" height="544" alt="chromacode" src="https://github.com/user-attachments/assets/5b6522ba-d99d-4114-9424-57d2c22680d6" />

### Text, represented through colours.

Chromacode is an experimental visual text-encoding system that represents characters using sequences of colours arranged in a grid.

The idea is simple: instead of representing text through conventional binary-oriented formats, what if we represented it through colour combinations?

This project explores that idea using Python.

## How does it work?

Chromacode uses a lookup table to assign each supported printable ASCII character a sequence of three numerical colour codes (`0–6`). A reference spreadsheet of the mapping is included at `data/reference/lookuptable.xlsx`.

The resulting sequences are arranged into the smallest square grid that fits (`width = 4 × chars_per_row − 1`), with black (`7`) separators between individual character encodings and a 1-cell black frame around the outside. Unused trailing slots are filled with a dedicated padding sequence (`White, Black, White` / `0, 7, 0`) that does not appear in the character table so decoders can distinguish padding from data.

### Colour mapping

| Code | Symbol | Colour | RGB |
|---|---|---|---|
| 0 | `W` | White | `(255, 255, 255)` |
| 1 | `R` | Red | `(255, 0, 0)` |
| 2 | `G` | Green | `(0, 255, 0)` |
| 3 | `B` | Blue | `(0, 0, 255)` |
| 4 | `C` | Cyan | `(0, 255, 255)` |
| 5 | `M` | Magenta | `(255, 0, 255)` |
| 6 | `Y` | Yellow | `(255, 255, 0)` |
| 7 | `.` | Black (separator / border / padding) | `(0, 0, 0)` |

Each character is represented by three colour cells.

## Current implementation

### Supported characters

Both encoders support all 95 printable ASCII characters:

- Uppercase English letters (`A–Z`)
- Lowercase English letters (`a–z`)
- Numerical digits (`0–9`)
- ASCII punctuation
- Spaces

Unsupported characters fall back to the encoding for `?`.

### What works today

- **Terminal encoder (`src/encoders/color.py`)**: Encodes input text and renders the Chromacode grid directly in the terminal using coloured ANSI backgrounds.
- **PNG renderer (`src/encoders/renderer.py`)**: Sanitizes input text, appends a 1-character position-weighted modulo-95 checksum, and generates a `32×32` px/cell PNG image (`output/rendered/chromacode.png`) alongside a matching text-grid file (`output/rendered/chromacode.txt`).
- **Prototype image decoder (`src/decoders/decoder.py`)**: Uses OpenCV to locate a Chromacode in an image or photograph via HSV saturation/value thresholding, estimates its four corners (extending the bottom edge for low-saturation padding rows), perspective-warps the grid (`output/debug/warped.png`), samples each cell's colour into a `WRGBCMY.` grid, and compares the result against `data/samples/test3_expected.txt`.
  - *Note*: The decoder currently uses hardcoded `11×11` grid dimensions (3 characters per row) and stops at colour-grid extraction—it does not yet map grids back to text or verify the checksum.
- **Experiments (`experiments/decoder2.py`)**: Standalone prototype for HSV saturation/brightness blob detection and bounding-box debugging.

## Repository structure

```text
chromacode/
├── data/
│   ├── reference/          # Character-to-colour lookup table (lookuptable.xlsx)
│   └── samples/            # Sample Chromacode images & expected grid output
├── experiments/            # Experimental computer-vision prototypes
├── output/
│   ├── debug/              # Intermediate debug images from decoder scripts
│   └── rendered/           # Generated PNG and text-grid outputs
├── src/
│   ├── encoders/
│   │   ├── color.py        # Terminal Chromacode renderer
│   │   └── renderer.py     # PNG & text-grid generator (with checksum)
│   └── decoders/
│       └── decoder.py      # Prototype OpenCV image-to-grid decoder
├── LICENSE                 # GNU AGPL v3.0
└── README.md
```

## Getting started

### Requirements

- Python 3
- `colorama` (for the terminal renderer)
- `pillow` (for the PNG renderer)
- `opencv-python` and `numpy` (for the prototype image decoder and experiments)

### Installation

Clone the repository and navigate into the project:

```bash
git clone https://github.com/PlayArMr/chromacode.git
cd chromacode
```

Install the dependencies you need (or all of them):

```bash
pip install colorama pillow opencv-python numpy
```

### Usage

**Render in the terminal:**

```bash
python src/encoders/color.py
```

Enter your text when prompted to display the Chromacode directly in your terminal.

**Generate a PNG image (with checksum):**

```bash
python src/encoders/renderer.py
```

Enter your text when prompted. This writes `output/rendered/chromacode.png` and `output/rendered/chromacode.txt`.

**Run the prototype image decoder:**

```bash
python src/decoders/decoder.py
```

Enter the path to an image (e.g., one of the files in `data/samples/`) when prompted. The script saves the perspective-warped grid to `output/debug/warped.png`, prints the sampled colour grid, and reports cell accuracy against `data/samples/test3_expected.txt`.

## What's next?

Chromacode is actively evolving. Planned next steps include:

- Automatic grid dimension detection in the decoder (removing hardcoded `11×11` dimensions).
- Reverse colour-to-character decoding and checksum verification to reconstruct the original text.
- Unifying shared encoding/lookup logic across scripts.
- More resilient colour calibration across varied lighting, cameras, and display conditions.
- Improved encoding efficiency and error correction.

## Project status

**Experimental — Work in Progress**

This is an exploration of visual information representation, not a replacement for established encoding standards or conventional QR codes.

## License

This project is licensed under the **GNU Affero General Public License v3.0** — see [LICENSE](LICENSE) for details.

## Contributing

Ideas, experiments, suggestions and constructive criticism are welcome!

Feel free to explore the code and open an issue if you find something interesting.

## Author

PlayArMr

GitHub: https://github.com/PlayArMr

---
