#!/usr/bin/env python3
"""ep036 title overlay: black Noto Sans Black on #FFD400 pill, top y=172
(ep029 v4 spec), text "Thưởng Tết 200 nghìn" 132px shrink to fit 980px.
Full-frame transparent PNG; ffmpeg shows it first 2s only (Richard
18/12: title pill 2s, not full video)."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pathlib
EP = pathlib.Path(__file__).resolve().parents[1]
OUT = EP / "edit" / "build-v1" / "title-overlay.png"
W, H = 1080, 1920
text = "Thưởng Tết 200 nghìn"
pad_x, pad_y, top = 44, 32, 172
size = 132
while size > 40:
    font = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Black.ttf", size)
    d0 = ImageDraw.Draw(Image.new("RGBA", (W, H)))
    bbox = d0.textbbox((0, 0), text, font=font)
    if (bbox[2] - bbox[0]) + pad_x * 2 <= 980:
        break
    size -= 4
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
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
d.text(((W - tw) / 2 - bbox[0], y0 + pad_y - bbox[1]), text,
       font=font, fill=(18, 18, 18, 255))
OUT.parent.mkdir(parents=True, exist_ok=True)
img.save(OUT)
print(f"title overlay: {OUT} font {size}px pill x{x0}-{x1} y{y0}-{y1}")
