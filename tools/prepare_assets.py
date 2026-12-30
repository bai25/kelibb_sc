# -*- coding: utf-8 -*-
"""从上游原始素材重建重启版图片与 GUI 素材（CI 可复现）。

原则：
1. 场景图不改色，只做 16:9 cover 适配（居中裁剪），避免模糊边与二次调色。
2. 立绘保持原始尺寸与颜色，不放大、不替换。
3. GUI 素材统一为深色悬疑视觉小说风，微圆角（4~8px）。
"""
import os
import shutil
from PIL import Image, ImageDraw, ImageFilter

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


def fit_cover(im, target=(1920, 1080)):
    """等比放大到覆盖目标尺寸后居中裁剪，不改变画面颜色。"""
    tw, th = target
    w, h = im.size
    if (w, h) == (tw, th):
        return im
    scale = max(tw / float(w), th / float(h))
    nw, nh = max(tw, int(round(w * scale))), max(th, int(round(h * scale)))
    big = im.resize((nw, nh), Image.LANCZOS)
    left = (nw - tw) // 2
    top = (nh - th) // 2
    return big.crop((left, top, left + tw, top + th))


bg_done = 0
for root, _, files in os.walk(IMG):
    for f in sorted(files):
        p = os.path.join(root, f)
        rel = os.path.relpath(p, IMG)
        if rel.startswith("reference/") or not f.lower().endswith((".webp", ".jpg", ".png")):
            continue
        im = Image.open(p)
        if is_sprite(rel):
            # 立绘：只缩小不放大，不改色、不裁剪、不替换
            if im.height > 1080:
                nw = int(round(im.width * 1080.0 / im.height))
                im = im.resize((nw, 1080), Image.LANCZOS)
                im.save(p, quality=95)
            continue
        rgb = fit_cover(im.convert("RGB"))
        rgb.save(p, quality=92)
        bg_done += 1

print("unified backgrounds:", bg_done, "sprites kept as-is")

# ------------------------------------------------------------
# 深色悬疑 VN GUI 素材（微圆角 4~8px）
# ------------------------------------------------------------
SS = 2
DARK = (9, 16, 23)
PANEL = (14, 25, 36, 236)
PANEL_HI = (20, 38, 54, 240)
EDGE = (70, 98, 120, 170)
ACCENT = (108, 186, 222, 255)
TEXT = (232, 238, 244, 255)


def rounded(size, radius, fill, outline=None, width=1, shadow=True):
    w, h = size
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pad = 4 * SS
    if shadow:
        d.rounded_rectangle([pad, pad + 3 * SS, w * SS - pad, h * SS - pad + 3 * SS],
                            radius=radius * SS, fill=(0, 0, 0, 70))
    d.rounded_rectangle([0, 0, w * SS - 1, h * SS - 1], radius=radius * SS,
                        fill=fill, outline=outline, width=width * SS)
    return im.resize((w, h), Image.LANCZOS)


def save(im, name):
    p = os.path.join(GUI, name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p + ".png")
    im.save(p + ".webp", quality=95)


# 对话框：底部深色渐变，顶部一条天青细线
w, h = 1920, 252
tb = Image.new("RGBA", (w, h), (0, 0, 0, 0))
d = ImageDraw.Draw(tb)
for y in range(h):
    a = int(150 + 92 * min(1.0, y / 70.0))
    d.line([(0, y), (w, y)], fill=DARK + (a,))
d.line([(0, 0), (w, 0)], fill=(108, 186, 222, 150), width=2)
save(tb, "textbox")

nb = rounded((330, 66), 5, (16, 34, 50, 246), ACCENT, 2)
d = ImageDraw.Draw(nb)
d.ellipse([18, 26, 32, 40], fill=ACCENT)
save(nb, "namebox")

save(rounded((1120, 76), 5, (13, 24, 35, 222), EDGE, 2), "button/choice_idle_background")
save(rounded((1120, 76), 5, (24, 52, 72, 240), ACCENT, 2), "button/choice_hover_background")
save(rounded((320, 62), 5, (13, 24, 35, 222), EDGE, 2), "button/idle_background")
save(rounded((320, 62), 5, (24, 52, 72, 240), ACCENT, 2), "button/hover_background")

for state, fill, out in [
    ("idle", (13, 24, 35, 200), (60, 86, 106, 130)),
    ("hover", (24, 52, 72, 235), ACCENT),
    ("selected_idle", (28, 58, 80, 235), ACCENT),
    ("selected_hover", (36, 76, 102, 245), (150, 214, 240, 255)),
    ("insensitive", (18, 26, 34, 120), (40, 52, 64, 90)),
]:
    save(rounded((360, 60), 5, fill, out, 2), "button/navigation_%s_background" % state)
for state, fill, out in [
    ("idle", (13, 24, 35, 200), (60, 86, 106, 130)),
    ("hover", (24, 52, 72, 235), ACCENT),
    ("selected_idle", (28, 58, 80, 235), ACCENT),
    ("selected_hover", (36, 76, 102, 245), (150, 214, 240, 255)),
    ("insensitive", (18, 26, 34, 120), (40, 52, 64, 90)),
]:
    save(rounded((160, 44), 4, fill, out, 1), "button/quick_%s_background" % state)
save(rounded((414, 309), 6, (13, 24, 35, 226), EDGE, 2), "button/slot_idle_background")
save(rounded((414, 309), 6, (24, 52, 72, 240), ACCENT, 2), "button/slot_hover_background")
save(rounded((96, 96), 6, PANEL, EDGE, 2), "frame")

nt = rounded((520, 60), 6, (14, 28, 40, 242), ACCENT, 2)
d = ImageDraw.Draw(nt)
d.ellipse([18, 22, 32, 36], fill=ACCENT)
save(nt, "notify")
save(rounded((960, 540), 8, (12, 22, 32, 246), EDGE, 2), "overlay/confirm")
save(rounded((960, 540), 8, (12, 22, 32, 246), EDGE, 2), "confirm_frame")

# 主菜单：左侧深色渐变，保证标题与菜单可读
ov = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
for x in range(1920):
    t = max(0.0, 1.0 - x / 1250.0)
    a = int(238 * (t ** 1.15))
    d.line([(x, 0), (x, 1080)], fill=(6, 12, 18, a))
save(ov, "overlay/main_menu")

gm = Image.new("RGBA", (1920, 1080), (9, 16, 23, 238))
save(gm, "overlay/game_menu")
save(gm, "game_menu")

mm = fit_cover(Image.open(os.path.join(IMG, "gate_day.webp")).convert("RGB"))
mm = mm.convert("RGBA")
mm.alpha_composite(ov)
# 顶部/底部轻微压暗，画面仍是原色
shade = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
d = ImageDraw.Draw(shade)
for y in range(1080):
    a = int(70 * (y / 1080.0) ** 1.6)
    d.line([(0, y), (1920, y)], fill=(0, 0, 0, a))
mm.alpha_composite(shade)
save(mm, "main_menu")

save(rounded((32, 32), 3, ACCENT), "bar/left")
save(rounded((32, 32), 3, (46, 62, 78, 255)), "bar/right")
save(rounded((32, 32), 3, ACCENT), "bar/top")
save(rounded((32, 32), 3, (46, 62, 78, 255)), "bar/bottom")

ic = rounded((128, 128), 10, (16, 32, 46, 255), ACCENT, 3, shadow=False)
d = ImageDraw.Draw(ic)
d.ellipse([34, 34, 94, 94], outline=(232, 238, 244, 235), width=4)
d.ellipse([54, 54, 74, 74], fill=ACCENT)
ic.save(os.path.join(GUI, "window_icon.png"))
ic.save(os.path.join(GUI, "window_icon.webp"), quality=95)

save(rounded((540, 820), 8, (12, 22, 32, 232), EDGE, 2), "main_menu_card")
save(rounded((980, 620), 8, (12, 22, 32, 242), EDGE, 2), "board_card")
save(rounded((360, 300), 6, (12, 22, 32, 226), EDGE, 2), "hud_card")

# 设置界面的勾选/滑块/滚动条：统一深色
save(rounded((32, 32), 4, (13, 24, 35, 235), EDGE, 2), "button/check_foreground")
save(rounded((32, 32), 4, (24, 52, 72, 245), ACCENT, 2), "button/check_selected_foreground")
save(rounded((32, 32), 16, (13, 24, 35, 235), EDGE, 2), "button/radio_foreground")
save(rounded((32, 32), 16, (24, 52, 72, 245), ACCENT, 2), "button/radio_selected_foreground")

for ori, size in (("horizontal", (26, 12)), ("vertical", (12, 26))):
    save(rounded(size, 4, (40, 56, 70, 220), None, 1, shadow=False),
         "scrollbar/%s_idle_bar" % ori)
    save(rounded(size, 4, (40, 56, 70, 220), None, 1, shadow=False),
         "scrollbar/%s_hover_bar" % ori)
    save(rounded(size, 4, (108, 186, 222, 235), None, 1, shadow=False),
         "scrollbar/%s_idle_thumb" % ori)
    save(rounded(size, 4, (150, 214, 240, 245), None, 1, shadow=False),
         "scrollbar/%s_hover_thumb" % ori)
    save(rounded(size, 4, (40, 56, 70, 220), None, 1, shadow=False),
         "slider/%s_idle_bar" % ori)
    save(rounded(size, 4, (40, 56, 70, 220), None, 1, shadow=False),
         "slider/%s_hover_bar" % ori)
    save(rounded((22, 22), 11, ACCENT, None, 1, shadow=False),
         "slider/%s_idle_thumb" % ori)
    save(rounded((22, 22), 11, (150, 214, 240, 255), None, 1, shadow=False),
         "slider/%s_hover_thumb" % ori)

print("Dark suspense VN GUI assets generated (micro-radius).")
