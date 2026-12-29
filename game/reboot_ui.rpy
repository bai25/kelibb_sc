# ============================================================
# 《可堡灵之校 · 六面之校》UI 层 — 日系视觉小说清爽风
# 浅色磨砂圆角 / 天青高光 / 柔和留白
# 本文件只负责界面呈现与音效接入，不改动任何剧情与玩法逻辑
# ============================================================

init offset = 1

## ------------------------------------------------------------
## 公共 CC0 界面音效（样式层全局接入）
## ------------------------------------------------------------
init python:
    style.button.hover_sound = "ui/ui_hover.ogg"
    style.button.activate_sound = "ui/ui_click.ogg"
    style.arch_item.hover_sound = "ui/ui_hover.ogg"
    style.arch_item.activate_sound = "ui/ui_click.ogg"
    style.arch_close.hover_sound = "ui/ui_hover.ogg"
    style.arch_close.activate_sound = "ui/ui_cancel.ogg"


## ------------------------------------------------------------
## 选项：圆角浅白卡片，悬停天青高亮
## ------------------------------------------------------------
screen choice(items):
    style_prefix "choice"

    vbox:
        xalign 0.5
        yalign 0.54
        spacing gui.choice_spacing

        for i in items:
            textbutton i.caption action i.action xsize 1060 ysize 74

style choice_button:
    background Frame("gui/button/choice_idle_background.webp", Borders(8, 8, 8, 8))
    hover_background Frame("gui/button/choice_hover_background.webp", Borders(8, 8, 8, 8))
    xpadding 40
    ypadding 12

style choice_button_text:
    color "#2E3A4A"
    hover_color "#FFFFFF"
    insensitive_color "#9AA8B4"
    size 30
    xalign 0.0


## ------------------------------------------------------------
## 标题画面：清爽日系 VN 标题板 + 校门实景
## ------------------------------------------------------------
screen main_menu():
    tag menu

    add "gui/main_menu.webp"

    # 左侧标题与菜单面板
    frame:
        xpos 108
        ypos 128
        xsize 540
        ysize 820
        background Image("gui/main_menu_card.webp", xalign=0.5, yalign=0.5)
        padding (42, 42, 42, 42)

        vbox:
            spacing 10
            text "KELIBAO · SCHOOL" size 17 color "#5BAEDB"
            text "六面之校" size 78 bold True color "#2E3A4A"
            null height 4
            frame:
                xsize 140
                ysize 4
                background Solid("#5BAEDB")
            null height 8
            text "可堡灵之校 · 重启版" size 23 color "#5E7084"
            text "[config.version]" size 15 color "#8496A8"
            null height 46

            textbutton "开始新学期" action Start() style "mm_btn"
            textbutton "读取记录" action Load() style "mm_btn"
            textbutton "系统设置" action ShowMenu("preferences") style "mm_btn"
            textbutton "关于本作" action ShowMenu("about") style "mm_btn"
            textbutton "离开" action Quit() style "mm_btn"

            if getattr(persistent, "reboot_clues", None):
                null height 18
                text ("●  已继承上轮线索 %d 条" % len(persistent.reboot_clues)) size 16 color "#3E92CE"

style mm_btn:
    xsize 440
    ysize 62
    background None
    hover_background Frame("gui/button/choice_hover_background.webp", Borders(8, 8, 8, 8))
    xpadding 26
    ypadding 10

style mm_btn_text:
    color "#2E3A4A"
    hover_color "#FFFFFF"
    size 27
    xalign 0.0


## ------------------------------------------------------------
## 提示条：圆角浅白胶囊 + 天青光点
## ------------------------------------------------------------
screen notify(message):
    zorder 100
    on "show" action Play("sound", "ui/ui_clue.ogg")

    frame:
        xalign 0.5
        ypos 42
        background Frame("gui/notify.webp", Borders(8, 8, 8, 8))
        padding (26, 12, 26, 12)
        hbox:
            spacing 12
            text "●" size 16 color "#5BAEDB" yalign 0.5
            text "[message]" size 22 color "#2E3A4A"
