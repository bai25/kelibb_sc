# ============================================================
# 《可堡灵之校 · 六面之校》重启版 — 日系校园纸感 HUD 与线索本
# 仅界面呈现，不含剧情与玩法逻辑
# ============================================================

default archive_sel = ""

screen game_hud_reboot():
    zorder 100
    frame:
        xalign 1.0
        yalign 0.0
        xmargin 18
        ymargin 18
        xsize 344
        background Frame("gui/hud_card.webp", Borders(10, 10, 10, 10))
        xpadding 18
        ypadding 12
        vbox:
            spacing 5
            xfill True
            hbox:
                spacing 8
                text "第 %d 天" % day size 21 bold True color "#2C3A46"
                text "·  %s · %s" % (day_name(), phase_name()) size 16 color "#6C7C8A"
            hbox:
                spacing 8
                text "行动" size 14 color "#7E8E9C" yalign 0.5
                for _i in range(3):
                    frame:
                        xsize 13
                        ysize 13
                        background ("#D9694F" if _i < ap else "#E4DACB")
            null height 1
            text ("主导：%s" % char_name(current_char)) size 18 bold True color "#D9694F"
            text CHARACTERS[current_char]["short"] size 14 color "#4E5E6C" xmaximum 300
            null height 1
            hbox:
                spacing 8
                text "精力" size 14 color "#6C7C8A" xsize 34 yalign 0.5
                bar:
                    xsize 144
                    ysize 9
                    value stamina / float(max(1, stamina_max))
                    left_bar Solid("#4F9E7F")
                    right_bar Solid("#E4DACB")
                text ("%d/%d" % (stamina, stamina_max)) size 13 color "#4E5E6C" yalign 0.5
            hbox:
                spacing 8
                text "警戒" size 14 color "#6C7C8A" xsize 34 yalign 0.5
                bar:
                    xsize 144
                    ysize 9
                    value alert / 100.0
                    left_bar Solid("#D9694F")
                    right_bar Solid("#E4DACB")
                text ("%d" % alert) size 13 color "#4E5E6C" yalign 0.5
            hbox:
                spacing 8
                text "登记" size 14 color "#6C7C8A" xsize 34 yalign 0.5
                bar:
                    xsize 144
                    ysize 9
                    value mask_progress / 100.0
                    left_bar Solid("#4A93BC")
                    right_bar Solid("#E4DACB")
                text ("%d%%" % mask_progress) size 13 color "#4E5E6C" yalign 0.5
            null height 1
            text ("可利币 %d　·　线索 %d　·　存活 %d/6" % (keli_coins, len(clues), alive_count())) size 14 color "#D9694F"
            if last_event:
                null height 1
                frame:
                    background Solid("#F5EEE0CC")
                    xpadding 7
                    ypadding 4
                    text last_event size 13 color "#4E5E6C" xmaximum 296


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
