"""Generate crisp, monochrome GIF sprites for Space Pong."""
from PIL import Image, ImageDraw

# Palette indices: transparent, outline, shadow, metal, light, highlight.
PALETTE = [(0, 0, 0), (12, 12, 12), (65, 65, 65),
           (135, 135, 135), (200, 200, 200), (255, 255, 255)]


def pixel_canvas(size):
    img = Image.new('P', size, 0)
    palette = [value for rgb in PALETTE for value in rgb]
    img.putpalette(palette + [0] * (768 - len(palette)))
    return img


def save_sprite(img, size, path):
    img.resize(size, Image.Resampling.NEAREST).save(
        path, format='GIF', transparency=0, optimize=False
    )


def create_paddle(path, size):
    img = pixel_canvas((10, 50))
    draw = ImageDraw.Draw(img)
    # Stepped outer hull and metallic frame.
    draw.rectangle((1, 0, 8, 49), fill=1)
    draw.rectangle((0, 2, 9, 47), fill=1)
    draw.rectangle((1, 2, 8, 47), fill=4)
    draw.rectangle((1, 3, 1, 46), fill=5)
    draw.rectangle((8, 3, 8, 46), fill=3)
    # Recessed central panel and repeated ventilation slots.
    draw.rectangle((3, 5, 6, 44), fill=2)
    for y in range(8, 43, 6):
        draw.rectangle((3, y, 6, y + 1), fill=4)
        draw.line((3, y, 6, y), fill=5)
    # Dark end caps and two bright status lights.
    for y in (3, 45):
        draw.rectangle((3, y, 6, y + 1), fill=1)
        draw.point((4, y), fill=5)
    save_sprite(img, size, path)


def create_asteroid(path, size):
    pixels = [
        '...111....',
        '..14431...',
        '.1454431..',
        '145224431.',
        '144324331.',
        '1344433221',
        '1334323221',
        '.13233221.',
        '..132221..',
        '...1111...',
    ]
    img = pixel_canvas((10, 10))
    for y, row in enumerate(pixels):
        for x, pixel in enumerate(row):
            if pixel != '.':
                img.putpixel((x, y), int(pixel))
    save_sprite(img, size, path)
