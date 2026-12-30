# -*- coding: utf-8 -*-
"""从上游原始素材重建重启版图片与 GUI 素材（CI 可复现）。

原则：
1. 16:9 场景图直接统一到 1920x1080；1:1 等非 16:9 场景图完整保留主体，
   左右用同图低频虚化压暗填充，不裁切、不调色。
2. 立绘保持原始尺寸与颜色，不放大、不替换。
3. GUI 素材统一为日系校园纸感风（暖白纸面 + 墨青文字 + 珊瑚红点缀），微圆角 4~6px。
"""
import os
import shutil
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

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


def fit_scene(im, target=(1920, 1080)):
    """16:9 图直接缩放到目标；非 16:9 图完整保留，左右虚化压暗填充，不裁切主体。"""
    tw, th = target
    w, h = im.size
    if (w, h) == (tw, th):
        return im
    if abs(w / float(h) - tw / float(th)) < 0.04:
        return im.resize((tw, th), Image.LANCZOS)
    # 非 16:9：背景取自同图，强虚化 + 压暗，作为氛围底
    bg = im.resize((tw, th), Image.LANCZOS).filter(ImageFilter.GaussianBlur(46))
    bg = ImageEnhance.Brightness(bg).enhance(0.46)
    bg = ImageEnhance.Color(bg).enhance(0.62)
    ratio = min(tw / float(w), th / float(h))
    nw, nh = int(round(w * ratio)), int(round(h * ratio))
    fg = im.resize((nw, nh), Image.LANCZOS)
    bg.paste(fg, ((tw - nw) // 2, (th - nh) // 2))
    return bg


bg_done = 0
for root, _, files in os.walk(IMG):
    for f in sorted(files):
        p = os.path.join(root, f)
        rel = os.path.relpath(p, IMG)
        if rel.startswith("reference/") or not f.lower().endswith((".webp", ".jpg", ".png")):
            continue
        im = Image.open(p)
        if is_sprite(rel):
            if im.height > 1080:
                nw = int(round(im.width * 1080.0 / im.height))
                im = im.resize((nw, 1080), Image.LANCZOS)
                im.save(p, quality=95)
            continue
        out = fit_scene(im.convert("RGB"))
        out.save(p, quality=92)
        bg_done += 1

print("unified backgrounds:", bg_done, "sprites kept as-is")

# ------------------------------------------------------------
# 日系校园纸感 GUI 素材（微圆角 4~6px）
# ------------------------------------------------------------
SS = 2
PAPER = (251, 246, 236, 236)
PAPER_SOFT = (247, 240, 226, 228)
PAPER_SOLID = (252, 248, 240, 246)
INK = (44, 58, 70)
INK_SOFT = (108, 124, 138)
CORAL = (217, 105, 79, 255)
CORAL_SOFT = (217, 105, 79, 210)
SKY = (111, 174, 208, 255)
EDGE = (212, 197, 175, 255)
EDGE_SOFT = (212, 197, 175, 190)
SHADOW = (60, 48, 34, 46)


def rounded(size, radius, fill, outline=None, width=1, shadow=True):
    w, h = size
    im = Image.new("RGBA", (w * SS, h * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    pad = 4 * SS
    if shadow:
        d.rounded_rectangle([pad, pad + 3 * SS, w * SS - pad, h * SS - pad + 3 * SS],
                            radius=radius * SS, fill=SHADOW)
    d.rounded_rectangle([0, 0, w * SS - 1, h * SS - 1], radius=radius * SS,
                        fill=fill, outline=outline, width=width * SS)
    return im.resize((w, h), Image.LANCZOS)


def save(im, name):
    p = os.path.join(GUI, name)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    im.save(p + ".png")
    im.save(p + ".webp", quality=95)


# 对话框：底部米白纸片渐变，顶部一条珊瑚细线
w, h = 1920, 252
tb = Image.new("RGBA", (w, h), (0, 0, 0, 0))
d = ImageDraw.Draw(tb)
for y in range(h):
    a = int(208 + 34 * min(1.0, y / 60.0))
    d.line([(0, y), (w, y)], fill=(251, 246, 236, a))
d.line([(0, 3), (w, 3)], fill=CORAL_SOFT, width=3)
save(tb, "textbox")

nb = rounded((330, 66), 4, CORAL, None, 1)
d = ImageDraw.Draw(nb)
d.ellipse([18, 26, 30, 38], fill=(255, 255, 255, 235))
save(nb, "namebox")

save(rounded((1120, 76), 5, PAPER, EDGE, 2), "button/choice_idle_background")
save(rounded((1120, 76), 5, CORAL, None, 1), "button/choice_hover_background")
save(rounded((320, 62), 5, PAPER, EDGE, 2), "button/idle_background")
save(rounded((320, 62), 5, CORAL, None, 1), "button/hover_background")

for state, fill, out in [
    ("idle", PAPER_SOFT, EDGE_SOFT),
    ("hover", (243, 225, 214, 240), CORAL),
    ("selected_idle", (250, 233, 224, 242), CORAL),
    ("selected_hover", CORAL, CORAL),
    ("insensitive", (240, 236, 228, 110), (212, 197, 175, 100)),
]:
    save(rounded((360, 60), 5, fill, out, 2), "button/navigation_%s_background" % state)
for state, fill, out in [
    ("idle", PAPER_SOFT, EDGE_SOFT),
    ("hover", (243, 225, 214, 240), CORAL),
    ("selected_idle", (250, 233, 224, 242), CORAL),
    ("selected_hover", CORAL, CORAL),
    ("insensitive", (240, 236, 228, 110), (212, 197, 175, 100)),
]:
    save(rounded((160, 44), 4, fill, out, 1), "button/quick_%s_background" % state)
save(rounded((414, 309), 5, PAPER_SOLID, EDGE, 2), "button/slot_idle_background")
save(rounded((414, 309), 5, CORAL, None, 1), "button/slot_hover_background")
save(rounded((96, 96), 5, PAPER_SOLID, EDGE, 2), "frame")

nt = rounded((520, 60), 5, PAPER_SOLID, CORAL_SOFT, 2)
d = ImageDraw.Draw(nt)
d.ellipse([18, 23, 31, 36], fill=CORAL)
save(nt, "notify")
save(rounded((960, 540), 6, PAPER_SOLID, EDGE, 2), "overlay/confirm")
save(rounded((960, 540), 6, PAPER_SOLID, EDGE, 2), "confirm_frame")

# 主菜单：左侧米白纸面渐变，右侧保留校门原图
ov = Image.new("RGBA", (1920, 1080), (0, 0, 0, 0))
d = ImageDraw.Draw(ov)
for x in range(1920):
    t = max(0.0, 1.0 - x / 1180.0)
    a = int(232 * (t ** 1.25))
    d.line([(x, 0), (x, 1080)], fill=(251, 246, 236, a))
save(ov, "overlay/main_menu")

gm = Image.new("RGBA", (1920, 1080), (249, 244, 234, 240))
save(gm, "overlay/game_menu")
save(gm, "game_menu")

src_mm = Image.open(os.path.join(IMG, "gate_day.webp")).convert("RGB")
tw, th = 1920, 1080
scale = max(tw / float(src_mm.width), th / float(src_mm.height))
nw, nh = int(round(src_mm.width * scale)), int(round(src_mm.height * scale))
mm = src_mm.resize((nw, nh), Image.LANCZOS).crop(
    ((nw - tw) // 2, (nh - th) // 2, (nw - tw) // 2 + tw, (nh - th) // 2 + th))
mm = mm.convert("RGBA")
mm.alpha_composite(ov)
save(mm, "main_menu")

save(rounded((32, 32), 3, CORAL), "bar/left")
save(rounded((32, 32), 3, (228, 218, 203, 255)), "bar/right")
save(rounded((32, 32), 3, CORAL), "bar/top")
save(rounded((32, 32), 3, (228, 218, 203, 255)), "bar/bottom")

ic = rounded((128, 128), 8, CORAL, (255, 255, 255, 245), 3, shadow=False)
d = ImageDraw.Draw(ic)
d.ellipse([34, 34, 94, 94], outline=(255, 255, 255, 235), width=4)
d.ellipse([54, 54, 74, 74], fill=(255, 255, 255, 245))
ic.save(os.path.join(GUI, "window_icon.png"))
ic.save(os.path.join(GUI, "window_icon.webp"), quality=95)

save(rounded((540, 820), 6, (251, 246, 236, 238), EDGE, 2), "main_menu_card")
save(rounded((980, 620), 6, (251, 246, 236, 246), EDGE, 2), "board_card")
save(rounded((360, 300), 5, (251, 246, 236, 240), EDGE, 2), "hud_card")

# HUD 顶部渐隐条：纸白纱从顶部向下淡出，不再用卡片块压在画面角落
hud = Image.new("RGBA", (1920, 160), (0, 0, 0, 0))
d = ImageDraw.Draw(hud)
for y in range(160):
    if y < 44:
        a = 206
    else:
        t = (y - 44) / 116.0
        a = int(206 * ((1.0 - t) ** 1.6))
    d.line([(0, y), (1920, y)], fill=(251, 246, 236, a))
save(hud, "hud_bar")

# 设置界面的勾选/滑块/滚动条：纸感暖色
save(rounded((32, 32), 4, PAPER_SOLID, EDGE, 2), "button/check_foreground")
save(rounded((32, 32), 4, CORAL, CORAL, 2), "button/check_selected_foreground")
save(rounded((32, 32), 16, PAPER_SOLID, EDGE, 2), "button/radio_foreground")
save(rounded((32, 32), 16, CORAL, CORAL, 2), "button/radio_selected_foreground")

for ori, size in (("horizontal", (26, 12)), ("vertical", (12, 26))):
    save(rounded(size, 4, (228, 218, 203, 235), None, 1, shadow=False),
         "scrollbar/%s_idle_bar" % ori)
    save(rounded(size, 4, (228, 218, 203, 235), None, 1, shadow=False),
         "scrollbar/%s_hover_bar" % ori)
    save(rounded(size, 4, (217, 105, 79, 235), None, 1, shadow=False),
         "scrollbar/%s_idle_thumb" % ori)
    save(rounded(size, 4, (230, 130, 106, 245), None, 1, shadow=False),
         "scrollbar/%s_hover_thumb" % ori)
    save(rounded(size, 4, (228, 218, 203, 235), None, 1, shadow=False),
         "slider/%s_idle_bar" % ori)
    save(rounded(size, 4, (228, 218, 203, 235), None, 1, shadow=False),
         "slider/%s_hover_bar" % ori)
    save(rounded((22, 22), 11, CORAL, None, 1, shadow=False),
         "slider/%s_idle_thumb" % ori)
    save(rounded((22, 22), 11, (230, 130, 106, 255), None, 1, shadow=False),
         "slider/%s_hover_thumb" % ori)

print("Paper-grain campus GUI assets generated (micro-radius).")
