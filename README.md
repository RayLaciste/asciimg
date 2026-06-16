# ASCII Art Image Converter

Convert any image into ASCII art using a brightness-mapped character scale. Output is saved as a plain text file, ready for terminals, READMEs, or retro aesthetics.

---

## Requirements

- Python 3.7+
- [Pillow](https://pillow.readthedocs.io/)
- NumPy

---

## Environment Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/ascii-art-converter.git
cd ascii-art-converter
```

### 2. Create and activate a virtual environment (recommended)

```bash
python -m venv venv
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

**Windows:**
```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install Pillow numpy
```

Or using a requirements file:

```bash
pip install -r requirements.txt
```

**`requirements.txt`:**
```
Pillow>=9.0.0
numpy>=1.21.0
```

---

## Usage

```bash
python ascii_converter.py <path_to_image>
```

**Example:**

```bash
python ascii_converter.py photo.jpg
```

The converted ASCII art is written to `output.txt` in the current working directory.

---

## How It Works

1. **Resize** — The input image is scaled to a fixed width of 200 characters while preserving the aspect ratio. Bicubic interpolation is used for smooth downsampling.
2. **Brightness mapping** — Each pixel's RGB values are averaged and normalized to a `[0, 1]` range.
3. **Character substitution** — The normalized brightness is mapped to a 70-character scale ordered from dark to light:

   ```
   $@B%8&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~<>i!lI;:,"^`'.
   ```

   Dense characters (`$`, `@`) represent dark regions; sparse characters (`.`, `'`) represent light regions.

4. **Output** — The resulting character grid is joined into a string and saved to `output.txt`.

---

## Configuration

The following values can be edited directly in the script to customize output:

| Variable | Default | Description |
|----------|---------|-------------|
| `new_w`  | `200`   | Output width in characters |
| `scale`  | 70-char string | Character palette (dark → light) |

Narrowing `new_w` produces a coarser, more abstract result. Widening it adds detail but may exceed terminal width.

---

## Output

The result is saved to `output.txt` in the current directory. To view it in the terminal:

```bash
cat output.txt
```

For best results, view in a monospaced font (e.g., Courier New, Fira Code, Menlo) and reduce your terminal font size if the art appears too large.

---

## Notes

- Images with transparency (RGBA/PNG) may produce unexpected brightness values. Convert to RGB before passing them in if needed.
- The aspect ratio correction accounts for character width but not character height — terminal fonts are typically taller than they are wide, so the output may appear vertically stretched. Adjusting `new_h` by a factor of ~0.55 can compensate for this.

---
