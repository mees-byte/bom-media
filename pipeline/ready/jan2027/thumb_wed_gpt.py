# Wed IRMAA cut thumbnail on Mees's ChatGPT photo (no AI text; our own text layer)
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
src, out = sys.argv[1], sys.argv[2]; W, H = 1280, 720
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; F = lambda s: ImageFont.truetype(FB, s)
def fw(t, s, mw):
    while F(s).getlength(t) > mw: s -= 2
    return s
im = Image.open(src).convert("RGB").crop((41, 0, 1158, 630)).resize((W, H), Image.LANCZOS)
im = ImageEnhance.Contrast(im).enhance(1.06)
g = Image.new("L", (W, H)); gd = ImageDraw.Draw(g)
for x in range(W): gd.line([(x, 0), (x, H)], fill=int(200 * max(0, 1 - x / (W * 0.52)) ** 1.3))
im = Image.composite(Image.new("RGB", (W, H), (10, 10, 14)), im, g); d = ImageDraw.Draw(im)
MW = 540
d.text((44, 110), "MEDICARE 2027", font=F(fw("MEDICARE 2027", 90, MW)), fill=(255, 255, 255), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
d.text((38, 255), "$711.80?", font=F(fw("$711.80?", 190, MW)), fill=(255, 214, 0), anchor="lm", stroke_width=8, stroke_fill=(0, 0, 0))
red = "BASED ON 2025 INCOME"; f = F(fw(red, 70, MW - 40)); w = f.getlength(red)
d.rectangle([40, 395, 40 + w + 40, 490], fill=(204, 38, 30)); d.text((60, 443), red, font=f, fill=(255, 255, 255), anchor="lm")
d.text((46, 590), "IRMAA · FORM SSA-44", font=F(fw("IRMAA · FORM SSA-44", 54, MW)), fill=(255, 255, 255), anchor="lm", stroke_width=5, stroke_fill=(0, 0, 0))
d.rectangle([0, 0, W, 12], fill=(204, 38, 30))
im.save(out, quality=92)
