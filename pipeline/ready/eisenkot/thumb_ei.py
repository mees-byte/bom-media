import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
src, out = sys.argv[1], sys.argv[2]; W, H = 1280, 720
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; F = lambda s: ImageFont.truetype(FB, s)
def fw(t, s, mw):
    while F(s).getlength(t) > mw: s -= 2
    return s
im = Image.open(src).convert("RGB"); s = max(W / im.width, H / im.height)
im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS); im = im.crop((im.width - W, (im.height - H) // 2, im.width, (im.height - H) // 2 + H))
im = ImageEnhance.Contrast(im).enhance(1.08)
g = Image.new("L", (W, H)); gd = ImageDraw.Draw(g)
for x in range(W): gd.line([(x, 0), (x, H)], fill=int(225 * max(0, 1 - x / (W * 0.62)) ** 1.2))
im = Image.composite(Image.new("RGB", (W, H), (10, 10, 14)), im, g); d = ImageDraw.Draw(im); MW = 640
d.text((44, 110), "NETANYAHU OUT", font=F(fw("NETANYAHU OUT", 96, MW)), fill=(255, 255, 255), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
d.text((40, 250), "YOUR WALLET?", font=F(fw("YOUR WALLET?", 150, MW)), fill=(255, 214, 0), anchor="lm", stroke_width=8, stroke_fill=(0, 0, 0))
red = "GAS · RAISE · $4B AID"; f = F(fw(red, 66, MW - 40)); w = f.getlength(red)
d.rectangle([40, 390, 40 + w + 40, 480], fill=(204, 38, 30)); d.text((60, 435), red, font=f, fill=(255, 255, 255), anchor="lm")
d.text((46, 585), "ISRAEL'S NEW LEADER", font=F(fw("ISRAEL'S NEW LEADER", 56, MW)), fill=(255, 255, 255), anchor="lm", stroke_width=5, stroke_fill=(0, 0, 0))
d.rectangle([0, 0, W, 12], fill=(204, 38, 30))
im.save(out, quality=92)
