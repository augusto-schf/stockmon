from pathlib import Path

from rich.color import Color
from rich.style import Style
from rich.text import Text

MASCOT_PATH = Path(__file__).parent / "assets" / "mascot.png"


def _is_background(pixel: tuple[int, int, int, int]) -> bool:
    r, g, b, a = pixel
    return a < 128 or (r > 235 and g > 235 and b > 235)


def render_banner(path: Path = MASCOT_PATH, width: int = 32) -> Text | None:
    """Convert a PNG into colored half-block characters for the terminal.

    Near-white or transparent pixels are treated as background and left empty.
    Returns None if the image or Pillow is not available.
    """
    try:
        from PIL import Image
    except ImportError:
        return None

    if not path.is_file():
        return None

    image = Image.open(path).convert("RGBA")

    mask = Image.new("L", image.size, 0)
    mask.putdata([0 if _is_background(p) else 255 for p in image.getdata()])
    bbox = mask.getbbox()
    if bbox is None:
        return None
    image = image.crop(bbox)

    height = max(2, round(image.height * width / image.width))
    height += height % 2
    image = image.resize((width, height), Image.NEAREST)
    pixels = image.load()

    text = Text()
    for y in range(0, height, 2):
        for x in range(width):
            top, bottom = pixels[x, y], pixels[x, y + 1]
            top_bg, bottom_bg = _is_background(top), _is_background(bottom)

            if top_bg and bottom_bg:
                text.append(" ")
            elif bottom_bg:
                text.append("▀", Style(color=Color.from_rgb(*top[:3])))
            elif top_bg:
                text.append("▄", Style(color=Color.from_rgb(*bottom[:3])))
            else:
                text.append("▀", Style(color=Color.from_rgb(*top[:3]),
                                       bgcolor=Color.from_rgb(*bottom[:3])))
        text.append("\n")

    return text
