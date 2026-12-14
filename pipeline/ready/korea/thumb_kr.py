import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps
src, out = sys.argv[1], sys.argv[2]; W, H = 1280, 720
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; F = lambda s: ImageFont.truetype(FB, s)
def fw(t, s, mw):
    while F(s).getlength(t) > mw: s -= 2
    return s
im = Image.open(src).convert("RGB"); s = max(W / im.width, H / im.height)
im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS); im = im.crop((im.width - W, (im.height - H) // 2, im.width, (im.height - H) // 2 + H))
g = Image.new("L", (W, H)); gd = ImageDraw.Draw(g)
for x in range(W): gd.line([(x, 0), (x, H)], fill=int(215 * max(0, 1 - x / (W * 0.62)) ** 1.2))
im = Image.composite(Image.new("RGB", (W, H), (10, 10, 14)), im, g); d = ImageDraw.Draw(im); MW = 660
d.text((44, 105), "PRESIDENT: \"BUY\"", font=F(fw("PRESIDENT: \"BUY\"", 92, MW)), fill=(255, 255, 255), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
d.text((40, 250), "−44%", font=F(200), fill=(255, 60, 50), anchor="lm", stroke_width=9, stroke_fill=(0, 0, 0))
red = "YOUR 401(k) NEXT?"; f = F(fw(red, 70, MW - 40)); w = f.getlength(red)
d.rectangle([40, 395, 40 + w + 40, 490], fill=(255, 214, 0)); d.text((60, 443), red, font=f, fill=(10, 10, 14), anchor="lm")
d.text((46, 590), "SOUTH KOREA CRASH", font=F(fw("SOUTH KOREA CRASH", 56, MW)), fill=(255, 255, 255), anchor="lm", stroke_width=5, stroke_fill=(0, 0, 0))
d.rectangle([0, 0, W, 12], fill=(204, 38, 30)); im.save(out, quality=92)
