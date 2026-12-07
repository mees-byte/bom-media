import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
D = sys.argv[1]; W, H = 1280, 720
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; F = lambda s: ImageFont.truetype(FB, s)
im = Image.open(os.path.join(D, "px", "shocked.jpg")).convert("RGB")
s = 760 / im.height; im = im.resize((int(im.width * s), 760), Image.LANCZOS)
im = ImageEnhance.Color(im).enhance(0.55); im = ImageEnhance.Contrast(im).enhance(1.2)
bg = Image.new("RGB", (W, H), (10, 10, 14)); bg.paste(im, (W - int(im.width * 0.92), -20)); im = bg
g = Image.new("L", (W, H)); gd = ImageDraw.Draw(g)
for x in range(W): gd.line([(x, 0), (x, H)], fill=int(240 * max(0, 1 - x / (W * 0.60)) ** 1.4))
im = Image.composite(Image.new("RGB", (W, H), (8, 8, 12)), im, g); d = ImageDraw.Draw(im)
def fw(t, s, mw):
    while F(s).getlength(t) > mw: s -= 4
    return s
d.text((46, 115), "BORN IN 1960", font=F(fw("BORN IN 1960", 120, 700)), fill=(255, 255, 255), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
d.text((40, 265), "OR BEFORE?", font=F(fw("OR BEFORE?", 200, 720)), fill=(255, 214, 0), anchor="lm", stroke_width=8, stroke_fill=(0, 0, 0))
t = "JANUARY CHECK"; f = F(fw(t, 86, 640)); w = f.getlength(t)
d.rectangle([40, 410, 40 + w + 44, 520], fill=(204, 38, 30)); d.text((62, 466), t, font=f, fill=(255, 255, 255), anchor="lm")
d.text((48, 600), "1 GROUP GETS NOTHING", font=F(fw("1 GROUP GETS NOTHING", 62, 700)), fill=(255, 255, 255), anchor="lm", stroke_width=5, stroke_fill=(0, 0, 0))
d.rectangle([0, 0, W, 12], fill=(204, 38, 30))
im.save(os.path.join(D, "thumb_A.png")); im.save(os.path.join(D, "thumb_A.jpg"), quality=92)
