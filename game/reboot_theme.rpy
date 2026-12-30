# ============================================================
# 《可堡灵之校 · 六面之校》深色悬疑 VN 主题参数覆盖
# 以 init 100 在原 gui.rpy 之后生效，避免修改 Ren'Py 默认模板
# ============================================================

init 100 python:
    gui.accent_color = '#6CBADF'
    gui.idle_color = '#9FB2C4'
    gui.idle_small_color = '#7E93A6'
    gui.hover_color = '#E8EEF4'
    gui.selected_color = '#6CBADF'
    gui.insensitive_color = '#5C6C7C88'
    gui.muted_color = '#3A5064'
    gui.hover_muted_color = '#4B6A84'
    gui.text_color = '#E8EEF4'
    gui.interface_text_color = '#E8EEF4'

    gui.textbox_height = 238
    gui.name_xpos = 96
    gui.name_ypos = -26
    gui.name_text_size = 31
    gui.name_text_color = '#FFFFFF'
    gui.dialogue_xpos = 120
    gui.dialogue_ypos = 72
    gui.dialogue_width = 1660

    gui.title_text_size = 84
    gui.text_size = 32
    gui.interface_text_size = 26
    gui.label_text_size = 30
    gui.notify_text_size = 22
    gui.game_menu_background = "gui/game_menu.webp"

    gui.choice_button_borders = Borders(8, 8, 8, 8)
    gui.choice_button_text_size = 30
    gui.choice_button_text_idle_color = '#E8EEF4'
    gui.choice_button_text_hover_color = '#FFFFFF'
    gui.choice_spacing = 16
    gui.navigation_spacing = 8
