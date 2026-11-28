# thumbnails for the MA $76B video. usage: python3 thumb_ma.py WORKDIR
import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageFilter
D = sys.argv[1]; W, H = 1280, 720
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
def F(s): return ImageFont.truetype(FB, s)
def cover(p, w, h):
    im = Image.open(p).convert("RGB"); s = max(w / im.width, h / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    return im.crop(((im.width - w) // 2, (im.height - h) // 2, (im.width - w) // 2 + w, (im.height - h) // 2 + h))
def make(bgname, big, mid, box, out):
    im = cover(os.path.join(D, "px", bgname + ".jpg"), W, H)
    im = ImageEnhance.Contrast(im).enhance(1.2)
    g = Image.new("L", (W, H)); gd = ImageDraw.Draw(g)
    for x in range(W): gd.line([(x, 0), (x, H)], fill=int(235 * max(0, 1 - x / (W * 0.78))))
    im = Image.composite(Image.new("RGB", (W, H), (8, 8, 12)), im, g)
    d = ImageDraw.Draw(im)
    # big number
    s = 230
    while F(s).getlength(big) > 820: s -= 6
    d.text((54, 250), big, font=F(s), fill=(255, 214, 0), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
    d.text((60, 410), mid, font=F(78), fill=(255, 255, 255), anchor="lm", stroke_width=5, stroke_fill=(0, 0, 0))
    f = F(74); w = f.getlength(box)
    d.rectangle([48, 490, 48 + w + 44, 600], fill=(204, 38, 30))
    d.text((70, 547), box, font=f, fill=(255, 255, 255), anchor="lm")
    d.rectangle([0, 0, W, 12], fill=(204, 38, 30))
    im.save(out + ".png"); im.convert("RGB").save(out + ".jpg", quality=92)
make("dome", "$76 BILLION", "EXTRA TO INSURERS?", "WHO PAYS?", os.path.join(D, "thumb_A"))
make("hundreds", "$175 A YEAR", "FOR MEDICARE ADVANTAGE", "EVEN IF YOU'RE NOT IN IT?", os.path.join(D, "thumb_B"))
