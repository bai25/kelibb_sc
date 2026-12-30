# ============================================================
# 《可堡灵之校 · 六面之校》重启版 — 日系校园纸感 HUD 与线索本
# 仅界面呈现，不含剧情与玩法逻辑
# ============================================================

default archive_sel = ""

screen game_hud_reboot():
    zorder 100

    add "gui/hud_bar.webp"

    if renpy.variant("touch"):
        # ---- 安卓 / 触屏布局：左上双行，避开顶部挖孔与右侧系统区 ----
        vbox:
            xpos 56
            ypos 34
            spacing 10

            hbox:
                spacing 14
                text ("第 %d 天" % day) size 30 bold True color "#2C3A46" yalign 0.5
                text phase_name() size 22 color "#6C7C8A" yalign 0.5
                null width 8
                for _i in range(3):
                    frame:
                        xsize 16
                        ysize 16
                        yalign 0.5
                        background ("#D9694F" if _i < ap else "#DCD2C2")
                null width 8
                text ("主导 %s" % char_name(current_char)) size 25 bold True color "#D9694F" yalign 0.5
                text CHARACTERS[current_char]["ability"] size 20 color "#7A8896" yalign 0.5

            hbox:
                spacing 26
                hbox:
                    spacing 8
                    text "精力" size 20 color "#6C7C8A" yalign 0.5
                    bar:
                        xsize 88
                        ysize 10
                        yalign 0.5
                        value stamina / float(max(1, stamina_max))
                        left_bar Solid("#4F9E7F")
                        right_bar Solid("#E0D6C6")
                    text ("%d" % stamina) size 20 color "#2C3A46" yalign 0.5
                hbox:
                    spacing 8
                    text "警戒" size 20 color "#6C7C8A" yalign 0.5
                    bar:
                        xsize 88
                        ysize 10
                        yalign 0.5
                        value alert / 100.0
                        left_bar Solid("#D9694F")
                        right_bar Solid("#E0D6C6")
                    text ("%d" % alert) size 20 color "#2C3A46" yalign 0.5
                hbox:
                    spacing 8
                    text "登记" size 20 color "#6C7C8A" yalign 0.5
                    bar:
                        xsize 88
                        ysize 10
                        yalign 0.5
                        value mask_progress / 100.0
                        left_bar Solid("#4A93BC")
                        right_bar Solid("#E0D6C6")
                    text ("%d%%" % mask_progress) size 20 color "#2C3A46" yalign 0.5

            text ("可利币 %d  ·  线索 %d  ·  存活 %d/6" % (keli_coins, len(clues), alive_count())) size 18 color "#6C7C8A"
    else:
        # ---- 桌面布局：顶部单行 ----
        hbox:
            xpos 44
            ypos 24
            spacing 16
            text ("第 %d 天" % day) size 26 bold True color "#2C3A46" yalign 0.5
            text phase_name() size 20 color "#6C7C8A" yalign 0.5
            null width 8
            for _i in range(3):
                frame:
                    xsize 14
                    ysize 14
                    yalign 0.5
                    background ("#D9694F" if _i < ap else "#DCD2C2")
            null width 8
            text ("主导 %s" % char_name(current_char)) size 22 bold True color "#D9694F" yalign 0.5
            text CHARACTERS[current_char]["ability"] size 18 color "#7A8896" yalign 0.5
            null width 4
            hbox:
                spacing 7
                text "精力" size 17 color "#6C7C8A" yalign 0.5
                bar:
                    xsize 84
                    ysize 9
                    yalign 0.5
                    value stamina / float(max(1, stamina_max))
                    left_bar Solid("#4F9E7F")
                    right_bar Solid("#E0D6C6")
                text ("%d" % stamina) size 17 color "#2C3A46" yalign 0.5
            hbox:
                spacing 7
                text "警戒" size 17 color "#6C7C8A" yalign 0.5
                bar:
                    xsize 84
                    ysize 9
                    yalign 0.5
                    value alert / 100.0
                    left_bar Solid("#D9694F")
                    right_bar Solid("#E0D6C6")
                text ("%d" % alert) size 17 color "#2C3A46" yalign 0.5
            hbox:
                spacing 7
                text "登记" size 17 color "#6C7C8A" yalign 0.5
                bar:
                    xsize 84
                    ysize 9
                    yalign 0.5
                    value mask_progress / 100.0
                    left_bar Solid("#4A93BC")
                    right_bar Solid("#E0D6C6")
                text ("%d%%" % mask_progress) size 17 color "#2C3A46" yalign 0.5

        hbox:
            xalign 1.0
            xoffset -44
            ypos 27
            spacing 10
            text ("可利币 %d" % keli_coins) size 17 color "#8A97A4"
            text "·" size 17 color "#C6BCAC"
            text ("线索 %d" % len(clues)) size 17 color "#8A97A4"
            text "·" size 17 color "#C6BCAC"
            text ("存活 %d/6" % alive_count()) size 17 color "#8A97A4"


screen clue_archive_screen():
    zorder 150
    modal True
    on "show" action Play("sound", "ui/ui_open.ogg")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 980
        ysize 620
        background Frame("gui/board_card.webp", Borders(12, 12, 12, 12))
        xpadding 26
        ypadding 20
        vbox:
            spacing 12
            xfill True
            hbox:
                xfill True
                text "线索本与随身物品" size 25 bold True color "#2C3A46" yalign 0.5
                textbutton "× 关闭" xalign 1.0 action [Play("sound", "ui/ui_cancel.ogg"), Return()] style "arch_close"

            hbox:
                spacing 14
                xfill True
                ysize 450
                # 左栏：线索目录
                frame:
                    xsize 360
                    ysize 450
                    background Solid("#F5EEE0EE")
                    xpadding 10
                    ypadding 10
                    viewport:
                        scrollbars "vertical"
                        mousewheel True
                        ysize 426
                        vbox:
                            spacing 5
                            if not clues:
                                text "还没有记下任何线索。" size 15 color "#8A97A4"
                            for cid in clues:
                                textbutton ("●  " + CLUES.get(cid, (cid, ""))[0]) action SetVariable("archive_sel", cid) style "arch_item"

                # 右栏：详情
                frame:
                    xfill True
                    ysize 450
                    background Solid("#FBF6ECF6")
                    xpadding 18
                    ypadding 16
                    vbox:
                        spacing 8
                        if archive_sel and archive_sel in clues:
                            text CLUES[archive_sel][0] size 22 bold True color "#D9694F"
                            text CLUES[archive_sel][1] size 16 color "#2C3A46" xmaximum 470
                            if archive_sel in getattr(persistent, "reboot_clues", []):
                                text "●  上轮线索已继承" size 13 color "#D9694F"
                        else:
                            text "点选左侧条目查看详情" size 16 color "#8A97A4"
                        null height 6
                        text "随身物品" size 17 bold True color "#D9694F"
                        if not items:
                            text "空" size 14 color "#8A97A4"
                        for iid in items:
                            text ("· %s — %s" % (ITEMS[iid][0], ITEMS[iid][1])) size 15 color "#4E5E6C"
                        null height 6
                        text "六人状态" size 17 bold True color "#D9694F"
                        for cid in CHARACTERS:
                            text ("%s %s：%s" % ("●" if alive[cid] else "×", CHARACTERS[cid]["name"], CHARACTERS[cid]["short"])) size 14 color ("#2C3A46" if alive[cid] else "#A8B4BE")

            text "注：六人皆无超能力。能打开哪扇门，取决于体型、体能、工具、旧档案知识与是否被人注意。" size 13 color "#8A97A4"

style arch_item:
    idle_background Solid("#00000000")
    hover_background Solid("#F3D9CF")
    hover_sound "ui/ui_hover.ogg"
    activate_sound "ui/ui_click.ogg"
    xfill True
    xpadding 10
    ypadding 6

style arch_item_text:
    color "#2C3A46"
    hover_color "#D9694F"
    size 15

style arch_close:
    idle_background Solid("#00000000")
    hover_background Solid("#F3D9CF")
    hover_sound "ui/ui_hover.ogg"
    activate_sound "ui/ui_cancel.ogg"
    xpadding 12
    ypadding 5

style arch_close_text:
    color "#4E5E6C"
    hover_color "#D9694F"
    size 16
