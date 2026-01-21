
from PIL import Image, ImageDraw
from datetime import date

from PIL import Image, ImageDraw
from datetime import date
import math

# Configuration
DOTS = 365
COLS = 19
DOT_SIZE = 14
PADDING = 8

BG_COLOR = "#0f0f0f"
DOT_FILLED = "#ffffff"
DOT_EMPTY = "#333333"

today = date.today()
day_of_year = min(today.timetuple().tm_yday, DOTS)

rows = math.ceil(DOTS / COLS)

width = COLS * (DOT_SIZE + PADDING) + PADDING
height = rows * (DOT_SIZE + PADDING) + PADDING

img = Image.new("RGB", (width, height), BG_COLOR)
draw = ImageDraw.Draw(img)

for i in range(DOTS):
    row = i // COLS
    col = i % COLS

    x = PADDING + col * (DOT_SIZE + PADDING)
    y = PADDING + row * (DOT_SIZE + PADDING)

    color = DOT_FILLED if i < day_of_year else DOT_EMPTY
    draw.ellipse((x, y, x + DOT_SIZE, y + DOT_SIZE), fill=color)

img.save("progress.png")
