# Chromacode
<img width="544" height="544" alt="chromacode" src="https://github.com/user-attachments/assets/5b6522ba-d99d-4114-9424-57d2c22680d6" />

### Text, represented through colours.

Chromacode is an experimental visual text-encoding system that represents characters using sequences of colours arranged in a grid.

The idea is simple: instead of representing text through conventional binary-oriented formats, what if we represented it through colour combinations?

This project explores that idea using Python.

## How does it work?

Chromacode uses a lookup table to assign each supported character a sequence of three numerical colour codes.

Each numerical code corresponds to a specific colour.

The resulting sequences are arranged into a square grid, with black separators distinguishing individual character encodings.

### Colour mapping

| Code | Colour |
|---|---|
| 0 | White |
| 1 | Red |
| 2 | Green |
| 3 | Blue |
| 4 | Cyan |
| 5 | Magenta |
| 6 | Yellow |
| 7 | Black (separator) |

Each character is represented by three colour cells.

## Current implementation

The current prototype supports:

- Uppercase English letters (A–Z)
- Lowercase English letters (a–z)
- Numerical digits (0–9)
- ASCII punctuation
- Spaces

The current implementation renders Chromacode directly in the terminal using coloured backgrounds.

Unsupported characters currently fall back to the encoding for `?`.

## Getting started

### Requirements

- Python 3
- Colorama

### Installation

Clone the repository:

```bash
git clone https://github.com/PlayArMr/chromacode.git
```

Navigate into the project:

```bash
cd chromacode
```

Install dependencies:

```bash
pip install colorama
```

### Running Chromacode

```bash
python src/encoders/color.py
```

Enter your text when prompted.

The program will generate a visual Chromacode representation directly in your terminal.

## What's next?

Chromacode is currently in its early experimental stage.

Some planned areas of development include:

- PNG image generation.
- A reverse decoder to reconstruct text.
- Image-based colour recognition.
- Improved encoding efficiency.
- Error detection and correction.
- Better handling of different display conditions.

## Project status

**Beta 0.1 — Experimental**

This is an exploration of visual information representation, not a replacement for established encoding standards or conventional QR codes.

## Contributing

Ideas, experiments, suggestions and constructive criticism are welcome!

Feel free to explore the code and open an issue if you find something interesting.

## Author
PlayArMr

GitHub: https://github.com/PlayArMr

---
