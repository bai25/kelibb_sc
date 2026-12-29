# ============================================================
# 《可堡灵之校 · 六面之校》日系 VN 主题参数覆盖
# 以 init 100 在原 gui.rpy 之后生效，避免修改 Ren'Py 默认模板
# ============================================================

init 100 python:
    gui.accent_color = '#5BAEDB'
    gui.idle_color = '#5E7084'
    gui.idle_small_color = '#8496A8'
    gui.hover_color = '#2F88C4'
    gui.selected_color = '#3E92CE'
    gui.insensitive_color = '#9AA8B477'
    gui.muted_color = '#8CC8E6'
    gui.hover_muted_color = '#B2DCF0'
    gui.text_color = '#2E3A4A'
    gui.interface_text_color = '#2E3A4A'

    gui.textbox_height = 238
    gui.name_xpos = 96
    gui.name_ypos = -26
    gui.name_text_size = 31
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
    gui.choice_button_text_idle_color = '#2E3A4A'
    gui.choice_button_text_hover_color = '#1B5E86'
    gui.choice_spacing = 18
    gui.navigation_spacing = 8
