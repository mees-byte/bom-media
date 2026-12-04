import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
D = sys.argv[1]; W, H = 1280, 720
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; F = lambda s: ImageFont.truetype(FB, s)
im = Image.open(os.path.join(D, "px", "dec31.jpg")).convert("RGB")
s = 820 / im.height; im = im.resize((int(im.width * s), 820), Image.LANCZOS)
bg = Image.new("RGB", (W, H), im.getpixel((im.width - 5, 5))); bg.paste(im, (W - int(im.width * 0.80), -50)); im = bg
im = ImageEnhance.Contrast(im).enhance(1.15)
g = Image.new("L", (W, H)); gd = ImageDraw.Draw(g)
for x in range(W): gd.line([(x, 0), (x, H)], fill=int(235 * max(0, 1 - x / (W * 0.62)) ** 1.6))
im = Image.composite(Image.new("RGB", (W, H), (8, 8, 12)), im, g); d = ImageDraw.Draw(im)
def fw(t, s, mw):
    while F(s).getlength(t) > mw: s -= 4
    return s
d.text((48, 170), "PAID DEC 31?", font=F(fw("PAID DEC 31?", 170, 760)), fill=(255, 214, 0), anchor="lm", stroke_width=7, stroke_fill=(0, 0, 0))
d.text((54, 330), "2 PAYMENTS IN DECEMBER", font=F(fw("2 PAYMENTS IN DECEMBER", 70, 740)), fill=(255, 255, 255), anchor="lm", stroke_width=5, stroke_fill=(0, 0, 0))
t = "NONE IN JANUARY"; f = F(fw(t, 80, 640)); w = f.getlength(t)
d.rectangle([44, 400, 44 + w + 44, 510], fill=(204, 38, 30)); d.text((66, 456), t, font=f, fill=(255, 255, 255), anchor="lm")
d.text((54, 600), "SOCIAL SECURITY · 2027", font=F(44), fill=(255, 255, 255), anchor="lm", stroke_width=4, stroke_fill=(0, 0, 0))
d.rectangle([0, 0, W, 12], fill=(204, 38, 30))
im.save(os.path.join(D, "thumb_A.png")); im.save(os.path.join(D, "thumb_A.jpg"), quality=92)
