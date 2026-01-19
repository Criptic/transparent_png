#!/usr/bin/env python3
"""Create a transparent PNG with a specified aspect ratio."""

import argparse
from PIL import Image


def create_transparent_png(aspect_width: int, aspect_height: int, base_size: int = 100) -> None:
    """Create a transparent PNG with the given aspect ratio.

    Args:
        aspect_width: The width component of the aspect ratio
        aspect_height: The height component of the aspect ratio
        base_size: Multiplier for the final image size (default 100)
    """
    width = aspect_width * base_size
    height = aspect_height * base_size

    # Create RGBA image (4 channels: Red, Green, Blue, Alpha)
    # All zeros = fully transparent
    img = Image.new('RGBA', (width, height), (0, 0, 0, 0))

    filename = f"aspect_ratio_{aspect_width}_{aspect_height}.png"
    img.save(filename)
    print(f"Created {filename} ({width}x{height} pixels)")


def main():
    parser = argparse.ArgumentParser(description="Create a transparent PNG with a specified aspect ratio")
    parser.add_argument("aspect_ratio", help="Aspect ratio in format 'width:height' (e.g., 16:9)")
    parser.add_argument("--base-size", type=int, default=100,
                        help="Base multiplier for image dimensions (default: 100)")

    args = parser.parse_args()

    try:
        width, height = map(int, args.aspect_ratio.split(':'))
        if width <= 0 or height <= 0:
            raise ValueError("Aspect ratio values must be positive integers")
    except ValueError as e:
        parser.error(f"Invalid aspect ratio format. Use 'width:height' (e.g., 16:9). {e}")

    create_transparent_png(width, height, args.base_size)


if __name__ == "__main__":
    main()
