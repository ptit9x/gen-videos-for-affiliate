#!/usr/bin/env python3
"""ep031 title overlay: black Noto Sans Black 132px on #FFD400 yellow pill,
pill top y=172 (ep029 v4 spec, Richard 12/12). Hair top ~y450 in sh010,
pill bottom ~375 clears face. Full-frame transparent PNG, t<2s."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import pathlib
EP = pathlib.Path(__file__).resolve().parents[1]
OUT = EP / "edit" / "build-v1" / "title-overlay.png"
W, H = 1080, 1920
text = "Thiệp Cưới"
font = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoSans-Black.ttf", 132)
img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(img)
bbox = d.textbbox((0, 0), text, font=font)
tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
pad_x, pad_y, top = 44, 32, 172
x0 = (W - tw) // 2 - pad_x
x1 = x0 + tw + pad_x * 2
y0, y1 = top, top + th + pad_y * 2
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
print(f"title overlay: {OUT} pill x{x0}-{x1} y{y0}-{y1}")
