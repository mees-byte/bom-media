# Buffett thumbnail: owner's use.ai image (right) + text left. usage: python3 thumb_wb.py SRC OUTBASE
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
W, H = 1280, 720
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
F = lambda s: ImageFont.truetype(FB, s)
im = Image.open(sys.argv[1]).convert("RGB")
s = max(W / im.width, H / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
im = im.crop((im.width - W, (im.height - H) // 2, im.width, (im.height - H) // 2 + H))   # keep the right side (face)
im = ImageEnhance.Contrast(im).enhance(1.08)
g = Image.new("L", (W, H)); gd = ImageDraw.Draw(g)
for x in range(W): gd.line([(x, 0), (x, H)], fill=int(225 * max(0, 1 - x / (W * 0.62)) ** 1.3))
im = Image.composite(Image.new("RGB", (W, H), (6, 10, 24)), im, g)
d = ImageDraw.Draw(im)
def fitw(t, s, mw):
    while F(s).getlength(t) > mw: s -= 4
    return s
d.text((44, 175), "$160", font=F(fitw("$160", 230, 600)), fill=(255, 214, 0), anchor="lm", stroke_width=7, stroke_fill=(0, 0, 0))
d.text((50, 320), "BILLION", font=F(fitw("BILLION", 150, 600)), fill=(255, 214, 0), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
d.text((52, 448), "AND HIS KIDS", font=F(fitw("AND HIS KIDS", 78, 560)), fill=(255, 255, 255), anchor="lm", stroke_width=5, stroke_fill=(0, 0, 0))
t = "KEEP ALMOST NONE"; f = F(fitw(t, 70, 560)); w = f.getlength(t)
d.rectangle([40, 505, 40 + w + 40, 605], fill=(204, 38, 30)); d.text((60, 557), t, font=f, fill=(255, 255, 255), anchor="lm")
d.rectangle([0, 0, W, 12], fill=(204, 38, 30))
im.save(sys.argv[2] + ".png"); im.save(sys.argv[2] + ".jpg", quality=92)
