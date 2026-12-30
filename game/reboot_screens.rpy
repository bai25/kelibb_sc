# ============================================================
# 《可堡灵之校 · 六面之校》重启版 — 日系 VN 清爽风 HUD 与线索本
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
        background Image("gui/hud_card.webp", xalign=0.5, yalign=0.5)
        xpadding 20
        ypadding 14
        vbox:
            spacing 6
            hbox:
                spacing 8
                text "第 %d 天" % day size 22 bold True color "#2E3A4A"
                text "·  %s · %s" % (day_name(), phase_name()) size 18 color "#5E7084"
            hbox:
                spacing 8
                text "行动" size 16 color "#8496A8" yalign 0.5
                for _i in range(3):
                    frame:
                        xsize 14
                        ysize 14
                        background ("#6CBADF" if _i < ap else "#D6E4EC")
            null height 3
            text ("主导：%s" % char_name(current_char)) size 20 bold True color "#3E92CE"
            text CHARACTERS[current_char]["short"] size 16 color "#5E7084"
            null height 3
            hbox:
                spacing 8
                text "精力" size 16 color "#5E7084" xsize 36
                bar:
                    xsize 116
                    ysize 9
                    value stamina / float(max(1, stamina_max))
                    left_bar Solid("#7FC4A4")
                    right_bar Solid("#DCE8EF")
                text ("%d/%d" % (stamina, stamina_max)) size 15 color "#5E7084"
            hbox:
                spacing 8
                text "警戒" size 16 color "#5E7084" xsize 36
                bar:
                    xsize 116
                    ysize 9
                    value alert / 100.0
                    left_bar Solid("#F2AE94")
                    right_bar Solid("#DCE8EF")
                text ("%d" % alert) size 15 color "#5E7084"
            hbox:
                spacing 8
                text "登记" size 16 color "#5E7084" xsize 36
                bar:
                    xsize 116
                    ysize 9
                    value mask_progress / 100.0
                    left_bar Solid("#7CBCE0")
                    right_bar Solid("#DCE8EF")
                text ("%d%%" % mask_progress) size 15 color "#5E7084"
            null height 3
            text ("可利币 %d　·　线索 %d　·　存活 %d/6" % (keli_coins, len(clues), alive_count())) size 16 color "#3E92CE"
            if last_event:
                null height 2
                frame:
                    background Solid("#EAF4FA99")
                    xpadding 8
                    ypadding 4
                    text last_event size 15 color "#5E7084" xmaximum 300


screen clue_archive_screen():
    zorder 150
    modal True
    on "show" action Play("sound", "ui/ui_open.ogg")

    frame:
        xalign 0.5
        yalign 0.5
        xsize 980
        ysize 620
        background Image("gui/board_card.webp", xalign=0.5, yalign=0.5)
        xpadding 26
        ypadding 20
        vbox:
            spacing 12
            xfill True
            hbox:
                xfill True
                text "线索本与随身物品" size 25 bold True color "#2E3A4A" yalign 0.5
                textbutton "× 关闭" xalign 1.0 action [Play("sound", "ui/ui_cancel.ogg"), Return()] style "arch_close"

            hbox:
                spacing 14
                xfill True
                ysize 450
                # 左栏：线索目录
                frame:
                    xsize 360
                    ysize 450
                    background Solid("#EDF6FCE8")
                    xpadding 10
                    ypadding 10
                    viewport:
                        scrollbars "vertical"
                        mousewheel True
                        ysize 426
                        vbox:
                            spacing 5
                            if not clues:
                                text "还没有记下任何线索。" size 15 color "#8496A8"
                            for cid in clues:
                                textbutton ("●  " + CLUES.get(cid, (cid, ""))[0]) action SetVariable("archive_sel", cid) style "arch_item"

                # 右栏：详情
                frame:
                    xfill True
                    ysize 450
                    background Solid("#F9FCFFEE")
                    xpadding 18
                    ypadding 16
                    vbox:
                        spacing 8
                        if archive_sel and archive_sel in clues:
                            text CLUES[archive_sel][0] size 22 bold True color "#3E92CE"
                            text CLUES[archive_sel][1] size 16 color "#2E3A4A" xmaximum 470
                            if archive_sel in getattr(persistent, "reboot_clues", []):
                                text "●  上轮线索已继承" size 13 color "#5BAEDB"
                        else:
                            text "点选左侧条目查看详情" size 16 color "#8496A8"
                        null height 6
                        text "随身物品" size 17 bold True color "#3E92CE"
                        if not items:
                            text "空" size 14 color "#8496A8"
                        for iid in items:
                            text ("· %s — %s" % (ITEMS[iid][0], ITEMS[iid][1])) size 15 color "#46586A"
                        null height 6
                        text "六人状态" size 17 bold True color "#3E92CE"
                        for cid in CHARACTERS:
                            text ("%s %s：%s" % ("●" if alive[cid] else "×", CHARACTERS[cid]["name"], CHARACTERS[cid]["short"])) size 14 color ("#2E3A4A" if alive[cid] else "#A8B4BE")

            text "注：六人皆无超能力。能打开哪扇门，取决于体型、体能、工具、旧档案知识与是否被人注意。" size 13 color "#8496A8"

style arch_item:
    idle_background Solid("#00000000")
    hover_background Solid("#D6ECF8")
    hover_sound "ui/ui_hover.ogg"
    activate_sound "ui/ui_click.ogg"
    xfill True
    xpadding 10
    ypadding 6

style arch_item_text:
    color "#3C5064"
    hover_color "#1B5E86"
    size 15

style arch_close:
    idle_background Solid("#00000000")
    hover_background Solid("#D6ECF8")
    hover_sound "ui/ui_hover.ogg"
    activate_sound "ui/ui_cancel.ogg"
    xpadding 12
    ypadding 5

style arch_close_text:
    color "#5E7084"
    hover_color "#1B5E86"
    size 16
