"""Generate print.png and demo.gif reflecting the dark-green showcase UI (PIL)."""
from PIL import Image, ImageDraw, ImageFont
import os

OUT = os.path.join(os.path.dirname(__file__), "..", "assets")
W, H = 1200, 760
BG = (4, 21, 12); CARD = (10, 46, 26); INK = (236, 253, 245); MUT = (167, 215, 192)
SHELVES = [("Public showcase shelf", (163, 230, 53), ["Fictional collection A", "Fictional collection B"]),
           ("On-hold shelf", (251, 191, 36), ["Fictional collection C", "Fictional collection D"]),
           ("Closed shelf — never public", (248, 113, 113), ["Fictional collection E", "Fictional collection F"])]

def font(size, bold=False):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else
              "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",):
        try: return ImageFont.truetype(p, size)
        except Exception: pass
    return ImageFont.load_default()

def frame(highlight=-1):
    img = Image.new("RGB", (W, H), BG); d = ImageDraw.Draw(img)
    d.ellipse([-220, -260, 520, 240], fill=(20, 83, 45))
    d.text((48, 36), "ARA 1370", font=font(20, True), fill=MUT)
    d.text((48, 66), "Curator of Indigenous Languages", font=font(42, True), fill=INK)
    d.text((48, 120), "Metadata only · fictional demo · restricted material is never public",
           font=font(19), fill=MUT)
    for i, (label, color, boxes) in enumerate(SHELVES):
        y = 168 + i * 188
        outline = color if i == highlight else (29, 92, 58)
        d.rounded_rectangle([48, y, W - 48, y + 168], 24, fill=CARD, outline=outline, width=4 if i == highlight else 2)
        d.ellipse([72, y + 22, 88, y + 38], fill=color)
        d.text((100, y + 18), label, font=font(23, True), fill=INK)
        d.text((W - 110, y + 12), "2", font=font(36, True), fill=color)
        for j, name in enumerate(boxes):
            x = 72 + j * 540
            d.rounded_rectangle([x, y + 62, x + 500, y + 128], 16, fill=(3, 25, 15), outline=(45, 110, 72))
            d.text((x + 20, y + 76), name, font=font(20, True), fill=INK)
            d.text((x + 20, y + 104), "language label as provided by the community (placeholder)",
                   font=font(14), fill=MUT)
        d.rounded_rectangle([64, y + 140, W - 64, y + 152], 6, fill=(124, 74, 33))
    return img

os.makedirs(OUT, exist_ok=True)
frame(0).save(os.path.join(OUT, "print.png"))
frames = [frame(i) for i in (-1, 0, 1, 2, 0)]
frames[0].save(os.path.join(OUT, "demo.gif"), save_all=True, append_images=frames[1:],
               duration=700, loop=0)
print("wrote assets/print.png assets/demo.gif")
