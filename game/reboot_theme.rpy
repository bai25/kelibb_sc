# ============================================================
# 《可堡灵之校 · 六面之校》日系校园纸感主题参数覆盖
# 浅米白纸面 + 墨青文字 + 珊瑚红点缀，与明亮动漫插画协调
# 以 init 100 在原 gui.rpy 之后生效，避免修改 Ren'Py 默认模板
# ============================================================

init 100 python:
    gui.accent_color = '#D9694F'
    gui.idle_color = '#5E6E7C'
    gui.idle_small_color = '#7E8E9C'
    gui.hover_color = '#D9694F'
    gui.selected_color = '#D9694F'
    gui.insensitive_color = '#A8B4BE88'
    gui.muted_color = '#D9CDB8'
    gui.hover_muted_color = '#E7D9C2'
    gui.text_color = '#2C3A46'
    gui.interface_text_color = '#2C3A46'

    gui.textbox_height = 238
    gui.name_xpos = 96
    gui.name_ypos = -26
    gui.name_text_size = 30
    gui.name_text_color = '#FFFFFF'
    gui.dialogue_xpos = 120
    gui.dialogue_ypos = 76
    gui.dialogue_width = 1660

    gui.title_text_size = 84
    gui.text_size = 32
    gui.interface_text_size = 26
    gui.label_text_size = 30
    gui.notify_text_size = 22
    gui.game_menu_background = "gui/game_menu.webp"

    gui.choice_button_borders = Borders(8, 8, 8, 8)
    gui.choice_button_text_size = 30
    gui.choice_button_text_idle_color = '#2C3A46'
    gui.choice_button_text_hover_color = '#FFFFFF'
    gui.choice_spacing = 16
    gui.navigation_spacing = 8
