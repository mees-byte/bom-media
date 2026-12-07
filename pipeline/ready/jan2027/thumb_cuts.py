import sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
D = sys.argv[1]; W, H = 1280, 720
FB = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"; F = lambda s: ImageFont.truetype(FB, s)
def fw(t, s, mw):
    while F(s).getlength(t) > mw: s -= 4
    return s
def make(photo, l1, big, red, l4, out, color=0.6):
    im = Image.open(os.path.join(D, "px", photo + ".jpg")).convert("RGB")
    s = max(W / im.width, 760 / im.height); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    im = ImageEnhance.Color(im).enhance(color); im = ImageEnhance.Contrast(im).enhance(1.15)
    bg = Image.new("RGB", (W, H), (10, 10, 14)); bg.paste(im, (W - im.width + int(im.width * 0.12), (H - im.height) // 2)); im = bg
    g = Image.new("L", (W, H)); gd = ImageDraw.Draw(g)
    for x in range(W): gd.line([(x, 0), (x, H)], fill=int(240 * max(0, 1 - x / (W * 0.62)) ** 1.4))
    im = Image.composite(Image.new("RGB", (W, H), (8, 8, 12)), im, g); d = ImageDraw.Draw(im)
    d.text((46, 115), l1, font=F(fw(l1, 100, 700)), fill=(255, 255, 255), anchor="lm", stroke_width=6, stroke_fill=(0, 0, 0))
    d.text((40, 260), big, font=F(fw(big, 190, 720)), fill=(255, 214, 0), anchor="lm", stroke_width=8, stroke_fill=(0, 0, 0))
    f = F(fw(red, 80, 660)); w = f.getlength(red)
    d.rectangle([40, 400, 40 + w + 44, 505], fill=(204, 38, 30)); d.text((62, 453), red, font=f, fill=(255, 255, 255), anchor="lm")
    d.text((48, 595), l4, font=F(fw(l4, 56, 700)), fill=(255, 255, 255), anchor="lm", stroke_width=5, stroke_fill=(0, 0, 0))
    d.rectangle([0, 0, W, 12], fill=(204, 38, 30))
    im.save(os.path.join(D, out + ".png")); im.save(os.path.join(D, out + ".jpg"), quality=92)
make("shocked2", "MEDICARE 2027", "$711.80?", "BASED ON 2025 INCOME", "IRMAA · FORM SSA-44", "thumb_wed")
make("cashier", "BORN IN 1960?", "AGE 67", "THE EARNINGS MISTAKE", "WORKING + SOCIAL SECURITY", "thumb_fri")
