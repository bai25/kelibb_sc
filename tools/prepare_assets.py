# -*- coding: utf-8 -*-
"""从上游原始素材重建重启版图片与 GUI 素材（CI 可复现）。"""
import os
import shutil
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter
import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = os.path.join(ROOT, "game")
IMG = os.path.join(G, "images")
GUI = os.path.join(G, "gui")
REF = os.path.join(ROOT, "reference")
os.makedirs(GUI, exist_ok=True)
os.makedirs(REF, exist_ok=True)

for f in ["style_reference.webp", "style_ref.jpg"]:
    p = os.path.join(IMG, f)
    if os.path.exists(p):
        shutil.move(p, os.path.join(REF, f))
for f in ["gate_day.jpg", "gameover.jpg"]:
    p = os.path.join(IMG, f)
    if os.path.exists(p):
        os.remove(p)

SPRITE_SUB = ("gbl/", "lx/")
SPRITE_SUFFIX = ("_normal.webp", "_happy.webp", "_angry.webp", "_fright.webp", "_sneaky.webp")


def is_sprite(rel):
    if rel.startswith(SPRITE_SUB):
        return True
    if rel.endswith(SPRITE_SUFFIX):
        return True
    return rel in ("blackman.webp", "mask_principal.webp")


def grade_rgb(im, vignette=0.20):
    im = ImageEnhance.Color(im).enhance(0.76)
    im = ImageEnhance.Contrast(im).enhance(1.05)
    im = ImageEnhance.Brightness(im).enhance(0.95)
    a = np.asarray(im, dtype=np.float32)
    lum = (0.299 * a[:, :, 0] + 0.587 * a[:, :, 1] + 0.114 * a[:, :, 2]) / 255.0
    shadow = np.clip(1.0 - lum * 2.0, 0, 1)[:, :, None] * 0.10
    highlight = np.clip((lum - 0.55) * 2.2, 0, 1)[:, :, None] * 0.06
    a = a * (1 - shadow - highlight) + np.array([18, 34, 42], np.float32) * shadow
    a += np.array([216, 184, 132], np.float32) * highlight
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    r = np.sqrt(((xx - w / 2) / (w / 2)) ** 2 + ((yy - h / 2) / (h / 2)) ** 2)
    v = np.clip((r - 0.55) / 0.75, 0, 1) * vignette
    a *= (1 - v)[:, :, None]
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8), "RGB")


def fit_16_9(im, target=(1920, 1080)):
    w, h = im.size
    tw, th = target
    if abs(w / h - tw / th) < 0.06:
        return im.resize(target, Image.LANCZOS)
    if w / h < 1.45:
        bg = im.resize(target, Image.LANCZOS).filter(ImageFilter.GaussianBlur(28))
        inner_w = int(th * w / h)
        fg = im.resize((inner_w, th), Image.LANCZOS)
        bg.paste(fg, ((tw - inner_w) // 2, 0))
        return bg
    scale = max(tw / w, th / h)
    nw, nh = int(w * scale), int(h * scale)
    big = im.resize((nw, nh), Image.LANCZOS)
    return big.crop(((nw - tw) // 2, (nh - th) // 2,
                     (nw - tw) // 2 + tw, (nh - th) // 2 + th))


bg_done = sp_done = 0
for root, _, files in os.walk(IMG):
    for f in sorted(files):
        p = os.path.join(root, f)
        rel = os.path.relpath(p, IMG)
        if rel.startswith("reference/") or not f.lower().endswith((".webp", ".jpg", ".png")):
            continue
        if is_sprite(rel):
            if rel == "blackman.webp":
                continue
            im = Image.open(p).convert("RGBA")
            ratio = 1000.0 / im.height
            nw = min(920, int(im.width * ratio))
            nh = int(im.height * (nw / im.width))
            im = im.resize((nw, nh), Image.LANCZOS)
            canvas = Image.new("RGBA", (960, 1040), (0, 0, 0, 0))
            canvas.paste(im, ((960 - nw) // 2, 1040 - nh))
            arr = np.asarray(canvas, dtype=np.float32)
            rgb = arr[:, :, :3]
            lum = (0.299 * rgb[:, :, 0] + 0.587 * rgb[:, :, 1] + 0.114 * rgb[:, :, 2]) / 255.0
            shadow = np.clip(1 - lum * 2, 0, 1)[:, :, None] * 0.08
            rgb = rgb * (1 - shadow) + np.array([24, 36, 44], np.float32) * shadow
            arr[:, :, :3] = np.clip(rgb * 0.94, 0, 255)
            Image.fromarray(arr.astype(np.uint8), "RGBA").save(p, quality=92)
            sp_done += 1
        else:
            im = Image.open(p).convert("RGB")
            out = grade_rgb(fit_16_9(im), vignette=0.14 if f.startswith("cg_") else 0.20)
            out.save(p, quality=90)
            bg_done += 1

im = Image.new("RGBA", (1024, 1024), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
d.polygon([(512, 210), (620, 240), (700, 330), (760, 620), (810, 1024),
           (214, 1024), (264, 620), (324, 330), (404, 240)], fill=(22, 28, 34, 255))
d.polygon([(512, 210), (404, 240), (324, 330), (300, 500),
           (724, 500), (700, 330), (620, 240)], fill=(30, 38, 46, 255))
d.polygon([(420, 250), (512, 470), (445, 540), (370, 330)], fill=(44, 54, 62, 255))
d.polygon([(604, 250), (512, 470), (579, 540), (654, 330)], fill=(44, 54, 62, 255))
d.line([(512, 470), (512, 1024)], fill=(198, 64, 58, 180), width=3)
d.ellipse([432, 96, 592, 286], fill=(36, 44, 52, 255))
d.polygon([(398, 132), (512, 96), (626, 132), (610, 152), (414, 152)], fill=(18, 23, 29, 255))
d.rectangle([420, 148, 604, 162], fill=(18, 23, 29, 255))
d.rectangle([452, 176, 572, 250], fill=(196, 188, 174, 255))
d.line([(462, 196), (562, 196)], fill=(120, 112, 100, 255), width=2)
d.line([(462, 214), (540, 214)], fill=(120, 112, 100, 255), width=2)
d.line([(462, 232), (552, 232)], fill=(198, 64, 58, 255), width=3)
d.rectangle([548, 520, 644, 616], fill=(132, 40, 38, 255), outline=(212, 175, 106, 255), width=3)
d.rectangle([558, 530, 634, 606], outline=(212, 175, 106, 180), width=1)
d.text((574, 548), "06", fill=(232, 224, 207, 255))
d.line([(512, 210), (620, 240), (700, 330), (760, 620)], fill=(95, 168, 156, 90), width=2)
d.line([(512, 210), (404, 240), (324, 330), (264, 620)], fill=(95, 168, 156, 90), width=2)
im.save(os.path.join(IMG, "blackman.webp"), quality=94)
print("unified backgrounds:", bg_done, "sprites:", sp_done, "+ blackman replaced")

# ---- 日系 VN 清爽风 GUI 素材（微圆角 3~8px）----
SS = 2
SKY = (108, 186, 222, 255)
PEACH = (244, 174, 148, 255)
BORDER = (255, 255, 255, 225)
EDGE_BLUE = (152, 203, 228, 200)
SHADOW = (40, 78, 108, 48)


def rounded(size, radius, fill, outline=None, width=1, shadow=True):
    w, h = size
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pad = 6 * SS
    if shadow:
        d.rounded_rectangle([pad, pad + 4 * SS, w * SS - pad, h * SS - pad + 4 * SS],
                            radius=radius * SS, fill=SHADOW)
    d.rounded_rectangle([0, 0, w * SS - 1, h * SS - 1], radius=radius * SS,
                        fill=fill, outline=outline, width=width * SS)
    return im.resize((w, h), Image.LANCZOS)


def save(im, name):
    p = os.path.join(GUI, name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p + ".png")
    im.save(p + ".webp", quality=95)


w, h = 1920, 252
tb = Image.new("RGBA", (w, h), (0, 0, 0, 0))
d = ImageDraw.Draw(tb)
for y in range(h):
    a = int(120 + 116 * min(1.0, y / 46.0))
    d.line([(0, y), (w, y)], fill=(246, 250, 253, a))
d.line([(0, 2), (w, 2)], fill=(108, 186, 222, 210), width=2)
glow = Image.new("RGBA", (w, h), (0, 0, 0, 0))
ImageDraw.Draw(glow).ellipse([-120, -160, 380, 120], fill=(255, 255, 255, 70))
tb = Image.alpha_composite(tb, glow.filter(ImageFilter.GaussianBlur(56)))
save(tb, "textbox")

nb = rounded((330, 66), 6, (104, 182, 220, 246), BORDER, 2)
d = ImageDraw.Draw(nb)
d.ellipse([18, 25, 32, 39], fill=(255, 255, 255, 235))
d.ellipse([22, 29, 28, 35], fill=PEACH)
save(nb, "namebox")

save(rounded((1120, 76), 6, (248, 251, 254, 226), BORDER, 2), "button/choice_idle_background")
ch = rounded((1120, 76), 6, (108, 186, 222, 240), (255, 255, 255, 245), 2)
ImageDraw.Draw(ch).ellipse([1062, 30, 1078, 46], fill=(255, 255, 255, 240))
save(ch, "button/choice_hover_background")
save(rounded((320, 62), 6, (248, 251, 254, 228), EDGE_BLUE, 2), "button/idle_background")
save(rounded((320, 62), 6, (108, 186, 222, 242), BORDER, 2), "button/hover_background")
for state, fill, out in [
    ("idle", (248, 251, 254, 210), EDGE_BLUE),
    ("hover", (108, 186, 222, 238), BORDER),
    ("selected_idle", (214, 238, 250, 240), SKY),
    ("selected_hover", (108, 186, 222, 246), BORDER),
    ("insensitive", (230, 238, 244, 130), (200, 214, 224, 120)),
]:
    save(rounded((360, 60), 6, fill, out, 2), "button/navigation_%s_background" % state)
save(rounded((180, 44), 4, (248, 251, 254, 220), EDGE_BLUE, 1), "button/quick_idle_background")
save(rounded((180, 44), 4, (108, 186, 222, 240), BORDER, 2), "button/quick_hover_background")
save(rounded((414, 309), 6, (248, 251, 254, 226), EDGE_BLUE, 2), "button/slot_idle_background")
save(rounded((414, 309), 6, (108, 186, 222, 238), BORDER, 2), "button/slot_hover_background")
save(rounded((96, 96), 6, (248, 251, 254, 232), EDGE_BLUE, 2), "frame")
nt = rounded((520, 60), 6, (252, 253, 255, 240), SKY, 2)
ImageDraw.Draw(nt).ellipse([18, 22, 32, 36], fill=SKY)
save(nt, "notify")
save(rounded((960, 540), 8, (248, 251, 254, 244), BORDER, 2), "overlay/confirm")
save(rounded((960, 540), 8, (248, 251, 254, 244), BORDER, 2), "confirm_frame")

ov = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
for x in range(1920):
    a = int(232 * (1 - x / 1320.0) ** 1.3) if x < 1320 else 0
    d.line([(x, 0), (x, 1080)], fill=(244, 249, 253, a))
save(ov, "overlay/main_menu")

gm = Image.new("RGBA", (1920, 1080), (238, 246, 252, 198))
glow = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
gd = ImageDraw.Draw(glow)
gd.ellipse([1260, -180, 2060, 560], fill=(255, 255, 255, 100))
gd.ellipse([-260, 640, 520, 1340], fill=(196, 230, 246, 110))
gm = Image.alpha_composite(gm, glow.filter(ImageFilter.GaussianBlur(90)))
save(gm, "overlay/game_menu")
save(gm, "game_menu")

mm = Image.open(os.path.join(IMG, "gate_day.webp")).convert("RGB").resize((1920, 1080), Image.LANCZOS)
mm = ImageEnhance.Color(mm).enhance(0.92)
mm = ImageEnhance.Brightness(mm).enhance(1.06)
mm = Image.blend(mm, Image.new("RGB", mm.size, (232, 244, 252)), 0.14).convert("RGBA")
mm.alpha_composite(ov)
save(mm, "main_menu")

save(rounded((32, 32), 3, SKY), "bar/left")
save(rounded((32, 32), 3, (222, 234, 242, 255)), "bar/right")
save(rounded((32, 32), 3, SKY), "bar/top")
save(rounded((32, 32), 3, (222, 234, 242, 255)), "bar/bottom")

ic = rounded((128, 128), 10, SKY, (255, 255, 255, 255), 3, shadow=False)
d = ImageDraw.Draw(ic)
d.ellipse([34, 34, 94, 94], outline=(255, 255, 255, 230), width=4)
d.ellipse([54, 54, 74, 74], fill=(255, 255, 255, 245))
ic.save(os.path.join(GUI, "window_icon.png"))
ic.save(os.path.join(GUI, "window_icon.webp"), quality=95)

save(rounded((540, 820), 8, (248, 251, 254, 236), BORDER, 2), "main_menu_card")
save(rounded((980, 620), 8, (248, 251, 254, 242), BORDER, 2), "board_card")
save(rounded((360, 300), 6, (248, 251, 254, 232), EDGE_BLUE, 2), "hud_card")
print("Japanese VN GUI assets generated (micro-radius).")
