# ============================================================
# 《可堡灵之校 · 六面之校》UI 层 — 深色悬疑视觉小说风
# 深蓝黑面板 / 天青高光 / 微圆角 / 高对比文字
# 本文件只负责界面呈现与音效接入，不改动任何剧情与玩法逻辑
# ============================================================

init offset = 1

## ------------------------------------------------------------
## 公共 CC0 界面音效（样式层全局接入）
## ------------------------------------------------------------
init python:
    style.button.hover_sound = "ui/ui_hover.ogg"
    style.button.activate_sound = "ui/ui_click.ogg"


## ------------------------------------------------------------
## 选项：深色卡片，悬停天青描边
## ------------------------------------------------------------
screen choice(items):
    style_prefix "choice"

    vbox:
        xalign 0.5
        yalign 0.56
        spacing gui.choice_spacing

        for i in items:
            textbutton i.caption action i.action xsize 1120 ysize 76

style choice_button:
    background Frame("gui/button/choice_idle_background.webp", Borders(8, 8, 8, 8))
    hover_background Frame("gui/button/choice_hover_background.webp", Borders(8, 8, 8, 8))
    xpadding 40
    ypadding 12

style choice_button_text:
    color "#E8EEF4"
    hover_color "#FFFFFF"
    insensitive_color "#6E7E8E"
    size 30
    xalign 0.5
    yalign 0.5


## ------------------------------------------------------------
## 标题画面：校门实景 + 深色渐变 + 深色菜单面板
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
        background Frame("gui/main_menu_card.webp", Borders(12, 12, 12, 12))
        padding (42, 42, 42, 42)

        vbox:
            spacing 10
            text "KELIBAO · SCHOOL" size 17 color "#6CBADF"
            text "六面之校" size 78 bold True color "#FFFFFF"
            null height 4
            frame:
                xsize 140
                ysize 3
                background Solid("#6CBADF")
            null height 8
            text "可堡灵之校 · 重启版" size 23 color "#B9C8D6"
            text "[config.version]" size 15 color "#7E93A6"
            null height 46

            textbutton "开始新学期" action Start() style "mm_btn"
            textbutton "读取记录" action ShowMenu("load") style "mm_btn"
            textbutton "系统设置" action ShowMenu("preferences") style "mm_btn"
            textbutton "关于本作" action ShowMenu("about") style "mm_btn"
            textbutton "离开" action Quit() style "mm_btn"

            if getattr(persistent, "reboot_clues", None):
                null height 18
                text ("●  已继承上轮线索 %d 条" % len(persistent.reboot_clues)) size 16 color "#6CBADF"

style mm_btn:
    xsize 440
    ysize 62
    background None
    hover_background Frame("gui/button/choice_hover_background.webp", Borders(8, 8, 8, 8))
    xpadding 26
    ypadding 10

style mm_btn_text:
    color "#E8EEF4"
    hover_color "#FFFFFF"
    size 27
    xalign 0.0


## ------------------------------------------------------------
## 提示条：深色胶囊 + 天青光点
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
            text "●" size 16 color "#6CBADF" yalign 0.5
            text "[message]" size 22 color "#E8EEF4"
