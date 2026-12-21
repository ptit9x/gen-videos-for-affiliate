#!/usr/bin/env python3
"""ep037 title overlay: black Noto Sans Black on #FFD400 pill, 2 lines
"Bị cướp nhưng / cướp cao 1m8" (manifest title), top y=110 so pill
ends above My's face (face top ~422px in sh010). Full-frame
transparent PNG; ffmpeg shows it first 2s only."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pathlib
EP = pathlib.Path(__file__).resolve().parents[1]
OUT = EP / "edit" / "build-v1" / "title-overlay.png"
W, H = 1080, 1920
lines = ["Bị cướp nhưng", "cướp cao 1m8"]
pad_x, pad_y, top, line_gap = 44, 30, 110, 14
size = 132
while size > 40:
    font = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Black.ttf", size)
    d0 = ImageDraw.Draw(Image.new("RGBA", (W, H)))
    widths, heights = [], []
    for ln in lines:
        bbox = d0.textbbox((0, 0), ln, font=font)
        widths.append(bbox[2] - bbox[0])
        heights.append(bbox[3] - bbox[1])
    if max(widths) + pad_x * 2 <= 980:
        break
    size -= 4
tw = max(widths)
th = sum(heights) + line_gap * (len(lines) - 1)
x0 = (W - tw) // 2 - pad_x
x1 = x0 + tw + pad_x * 2
y0, y1 = top, top + th + pad_y * 2
img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
shadow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
ImageDraw.Draw(shadow).rounded_rectangle(
    [x0, y0 + 10, x1, y1 + 10], radius=46, fill=(0, 0, 0, 100))
img = Image.alpha_composite(img, shadow.filter(ImageFilter.GaussianBlur(9)))
d = ImageDraw.Draw(img)
d.rounded_rectangle([x0, y0, x1, y1], radius=46, fill=(255, 212, 0, 255))
y = y0 + pad_y
for ln, w_ln, h_ln in zip(lines, widths, heights):
    bbox = d.textbbox((0, 0), ln, font=font)
    d.text(((W - w_ln) / 2 - bbox[0], y - bbox[1]), ln,
           font=font, fill=(18, 18, 18, 255))
    y += h_ln + line_gap
OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT)
print(f"title overlay: {OUT} font {size}px pill x{x0}-{x1} y{y0}-{y1}")
