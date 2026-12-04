"""Compose the YouTube thumbnail with PIL — crisp type, no browser needed."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1280, 720
AMBER = (255, 180, 84)
AMBER_DIM = (192, 124, 47)
CREAM = (239, 228, 205)
SAND = (205, 194, 174)
GREEN = (127, 155, 141)
BROWN = (138, 116, 80)
BG = (15, 13, 10)

FD = "/usr/share/fonts/truetype/dejavu/"
serif_b = FD + "DejaVuSerif-Bold.ttf"
sans_b = FD + "DejaVuSans-Bold.ttf"
sans = FD + "DejaVuSans.ttf"
mono = FD + "DejaVuSansMono.ttf"
mono_b = FD + "DejaVuSansMono-Bold.ttf"


def spaced(draw, xy, text, font, fill, tracking):
    """Draw letter-spaced text (PIL has no tracking)."""
    x, y = xy
    for ch in text:
        draw.text((x, y), ch, font=font, fill=fill)
        x += draw.textlength(ch, font=font) + tracking
    return x


# ---- background with an amber glow -----------------------------------------
im = Image.new("RGB", (W, H), BG)
glow = Image.new("RGB", (W, H), (0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([760, 60, 1420, 560], fill=(52, 34, 14))
gd.ellipse([-120, -160, 460, 320], fill=(30, 20, 8))
glow = glow.filter(ImageFilter.GaussianBlur(120))
im = Image.blend(im, Image.blend(im, glow, 0.55), 0.85)
d = ImageDraw.Draw(im)

# ---- headline block --------------------------------------------------------
f_eyebrow = ImageFont.truetype(mono, 19)
spaced(d, (64, 54), "KIROWEEN 2026  \u00b7  RESURRECTION", f_eyebrow, AMBER_DIM, 4.4)

f_h1 = ImageFont.truetype(serif_b, 118)
d.text((62, 84), "DEAD ", font=f_h1, fill=CREAM)
x_after = 62 + d.textlength("DEAD ", font=f_h1)
d.text((x_after, 84), "LETTER", font=f_h1, fill=AMBER)

f_sub = ImageFont.truetype(sans_b, 44)
d.text((64, 226), "Tear it. Send it anyway.", font=f_sub, fill=AMBER)

f_claim = ImageFont.truetype(sans, 26)
d.text((64, 296), "Any ", font=f_claim, fill=SAND)
x = 64 + d.textlength("Any ", font=f_claim)
d.text((x, 296), "8 of the 14", font=ImageFont.truetype(sans_b, 26), fill=CREAM)
x += d.textlength("8 of the 14", font=ImageFont.truetype(sans_b, 26))
d.text((x, 296), " paper strips still resurrect the exact", font=f_claim, fill=SAND)
d.text((64, 332), "message \u2014 QR + telegram letters, sealed with SHA-256.",
       font=f_claim, fill=SAND)

# ---- the real torn tape, framed --------------------------------------------
band = Image.open("/tmp/band.png").convert("RGB").resize((1152, 264), Image.LANCZOS)
bx, by = 64, 410
# soft amber halo behind the band
halo = Image.new("RGB", (W, H), (0, 0, 0))
ImageDraw.Draw(halo).rectangle([bx - 18, by - 18, bx + 1152 + 18, by + 264 + 18],
                               fill=(40, 26, 10))
halo = halo.filter(ImageFilter.GaussianBlur(45))
im = Image.blend(im, halo, 0.35)
d = ImageDraw.Draw(im)
im.paste(band, (bx, by))
d.rectangle([bx, by, bx + 1151, by + 263], outline=(96, 62, 24), width=2)

# ---- badge on the band -----------------------------------------------------
f_pill = ImageFont.truetype(mono_b, 19)
label = "8/14 ALIVE \u00b7 6 LOST"
tw = d.textlength(label, font=f_pill)
px2, py1 = bx + 1152 - 14, by
d.rectangle([px2 - tw - 32, py1, px2, py1 + 42], fill=AMBER)
d.text((px2 - tw - 16, py1 + 11), label, font=f_pill, fill=(36, 26, 12))

# ---- footer ---------------------------------------------------------------
f_foot = ImageFont.truetype(mono, 17)
spaced(d, (64, 686), "NO NETWORK \u00b7 NO SERVER \u00b7 NO API KEY", f_foot, BROWN, 2.2)
right = "VERIFIED \u00b7 SHA-256"
d.text((64 + 1152 - d.textlength(right, font=f_foot), 686), right, font=f_foot, fill=GREEN)

im.save("/home/user/kiroween-2026/docs/evidence/youtube-thumbnail.png", optimize=True)
print("saved", im.size)
