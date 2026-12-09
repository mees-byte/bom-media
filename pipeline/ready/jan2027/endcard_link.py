# Overlay for the cut's outro: long-video thumbnail inside the WATCH NEXT box + "link in description" band
import sys
from PIL import Image, ImageDraw, ImageFont
thumb, out = sys.argv[1], sys.argv[2]
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
x0, y0, x1, y1 = 1068, 303, 1805, 713  # inside the white box of the outro
ov = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
t = Image.open(thumb).convert("RGB").resize((x1 - x0, y1 - y0), Image.LANCZOS)
ov.paste(t, (x0, y0))
d = ImageDraw.Draw(ov); f = ImageFont.truetype(FB, 40)
txt = "FULL VIDEO · LINK IN DESCRIPTION ↓"
w = f.getlength(txt); bx = (x0 + x1) / 2 - w / 2 - 22
d.rectangle([bx, y1 + 18, bx + w + 44, y1 + 84], fill=(204, 38, 30, 255))
d.text(((x0 + x1) / 2, y1 + 51), txt, font=f, fill=(255, 255, 255, 255), anchor="mm")
ov.save(out)
