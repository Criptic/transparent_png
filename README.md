# Transparent PNG Generator

A Python script that creates transparent PNG images with a specified aspect ratio.

## Requirements

- Python 3
- Pillow

```bash
pip install Pillow
```

## Usage

```bash
python create_transparent_png.py <aspect_ratio> [--base-size SIZE]
```

### Arguments

| Argument | Description |
|----------|-------------|
| `aspect_ratio` | Aspect ratio in `width:height` format (e.g., `16:9`, `4:3`) |
| `--base-size` | Multiplier for image dimensions (default: 100) |

### Examples

Create a 16:9 transparent PNG (1600x900 pixels):
```bash
python create_transparent_png.py 16:9
```

Create a 4:3 transparent PNG with larger dimensions (800x600 pixels):
```bash
python create_transparent_png.py 4:3 --base-size 200
```

Create a 1:1 square transparent PNG (500x500 pixels):
```bash
python create_transparent_png.py 1:1 --base-size 500
```

## Output

The script creates a file named `aspect_ratio_X_Y.png` where X and Y are the aspect ratio values.
