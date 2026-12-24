# Пользовательский интерфейс: диалоги, главное меню, навигация, сохранения, настройки и история

screen say(who, what):
    window at window_fade_in:
        id "window"
        xalign 0.5 yalign 1.0 xfill True ysize 355
        background "#0d1521e8"
        padding (0, 0)
        add Solid("#60a5fa55") xsize 1920 ysize 3 ypos 0
        vbox:
            xpos 0.06 ypos 34 xmaximum 0.88 spacing 16
            if who is not None:
                text who id "who" size 44 outlines [(2, "#00000099", 0, 0)]
            text what id "what" size 40 line_spacing 6 outlines [(1, "#00000088", 0, 0)]

screen choice(items):
    vbox:
        xalign 0.5 yalign 0.44 spacing 20
        for idx, item in enumerate(items):
            textbutton item.caption at choice_pop_in(idx * 0.06):
                action item.action
                xsize 1040
                background "#131f30ee"
                hover_background "#2b466b"
                padding (34, 18)
                text_size 32
                text_xalign 0.5
                text_text_align 0.5
                text_xmaximum 960
                text_color "#f1f5f9"
                text_hover_color "#ffffff"

screen location_label():
    zorder 5
    if location_name:
        frame at location_slide_in:
            xalign 0.97 yalign 0.035
            background "#0d1521cc"
            padding (26, 12)
            text location_name size 30 color "#f8fafc" outlines [(1, "#00000088", 0, 0)]

screen quick_menu():
    zorder 10
    if quick_menu:
        hbox:
            xalign 0.98 yalign 0.985 spacing 20
            textbutton "Назад" action Rollback() text_size 24 text_color "#cbd5e1" text_hover_color "#ffffff" text_insensitive_color "#475569"
            textbutton "История" action ShowMenu("history") text_size 24 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "Отношения" action ShowMenu("relationships") text_size 24 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "Пропуск" action Skip() alternate Skip(fast=True, confirm=True) text_size 24 text_color "#cbd5e1" text_hover_color "#ffffff" text_selected_color "#60a5fa"
            textbutton "Авто" action Preference("auto-forward", "toggle") text_size 24 text_color "#cbd5e1" text_hover_color "#ffffff" text_selected_color "#60a5fa"
            textbutton "Сохранить" action ShowMenu("save") text_size 24 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "Загрузить" action ShowMenu("load") text_size 24 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "Настройки" action ShowMenu("preferences") text_size 24 text_color "#cbd5e1" text_hover_color "#ffffff"

init python:
    config.overlay_screens.append("quick_menu")
    config.overlay_screens.append("ambient_particles")

default quick_menu = True

screen main_menu():
    tag menu
    add "images/backgrounds/01_university_exterior.png" at bg_ken_burns
    add Solid("#0c1420a8")
    add "images/ui/leaf_gold.png" at leaf_drift(0.14, -0.08, 0.22, 11.0, 0.0, 0.72)
    add "images/ui/leaf_amber.png" at leaf_drift(0.45, -0.10, 0.20, 12.5, 2.5, 0.62)
    add "images/ui/leaf_gold.png" at leaf_drift(0.76, -0.07, 0.18, 10.2, 4.8, 0.66)

    frame:
        xalign 0.5 yalign 0.5
        xsize 1020
        background "#0d1624e2"
        padding (64, 52)
        vbox:
            xalign 0.5 spacing 20
            xfill True
            text "Вика в большом университете" size 60 color "#ffffff" xalign 0.5 text_align 0.5 outlines [(3, "#000000aa", 0, 0)]
            text "Версия [config.version] · Шестая война за Святой тубус" size 28 color "#93c5fd" xalign 0.5
            add Solid("#60a5fa44") xsize 620 ysize 2 xalign 0.5
            null height 8
            textbutton "Начать" action Start() xalign 0.5 xsize 460 background "#1e40af" hover_background "#2563eb" padding (28, 16) text_size 32 text_xalign 0.5 text_color "#ffffff"
            textbutton "Загрузить" action ShowMenu("load") xalign 0.5 xsize 460 background "#192b45" hover_background "#2a4770" padding (28, 16) text_size 32 text_xalign 0.5 text_color "#f1f5f9"
            textbutton "Галерея" action ShowMenu("gallery") xalign 0.5 xsize 460 background "#192b45" hover_background "#2a4770" padding (28, 16) text_size 32 text_xalign 0.5 text_color "#f1f5f9"
            textbutton "Настройки" action ShowMenu("preferences") xalign 0.5 xsize 460 background "#192b45" hover_background "#2a4770" padding (28, 16) text_size 32 text_xalign 0.5 text_color "#f1f5f9"
            textbutton "Выход" action Quit(confirm=not main_menu) xalign 0.5 xsize 460 background "#232a36" hover_background "#522b38" padding (28, 16) text_size 32 text_xalign 0.5 text_color "#f1f5f9"

screen navigation():
    frame:
        xpos 0.02 ypos 0.04 xsize 355 ysize 0.92
        background "#0e1726e8"
        padding (22, 30)
        vbox:
            spacing 14
            xfill True
            text "Меню" size 38 color "#93c5fd" xpos 8
            add Solid("#60a5fa33") xsize 310 ysize 2
            null height 6
            textbutton "Вернуться" action Return() xsize 310 background "#1e3a5f" hover_background "#2b5285" padding (20, 13) text_size 28 text_color "#ffffff"
            textbutton "История" action ShowMenu("history") xsize 310 background "#162336" hover_background "#263c5c" selected_background "#2563eb" padding (20, 13) text_size 28 text_color "#e2e8f0" text_selected_color "#ffffff"
            if not main_menu:
                textbutton "Отношения" action ShowMenu("relationships") xsize 310 background "#162336" hover_background "#263c5c" selected_background "#2563eb" padding (20, 13) text_size 28 text_color "#e2e8f0" text_selected_color "#ffffff"
            textbutton "Галерея" action ShowMenu("gallery") xsize 310 background "#162336" hover_background "#263c5c" selected_background "#2563eb" padding (20, 13) text_size 28 text_color "#e2e8f0" text_selected_color "#ffffff"
            if not main_menu:
                textbutton "Сохранить" action ShowMenu("save") xsize 310 background "#162336" hover_background "#263c5c" selected_background "#2563eb" padding (20, 13) text_size 28 text_color "#e2e8f0" text_selected_color "#ffffff"
            textbutton "Загрузить" action ShowMenu("load") xsize 310 background "#162336" hover_background "#263c5c" selected_background "#2563eb" padding (20, 13) text_size 28 text_color "#e2e8f0" text_selected_color "#ffffff"
            textbutton "Настройки" action ShowMenu("preferences") xsize 310 background "#162336" hover_background "#263c5c" selected_background "#2563eb" padding (20, 13) text_size 28 text_color "#e2e8f0" text_selected_color "#ffffff"
            if not main_menu:
                textbutton "Главное меню" action MainMenu() xsize 310 background "#1b2636" hover_background "#2f425c" padding (20, 13) text_size 28 text_color "#e2e8f0"
            null height 10
            textbutton "Выход" action Quit(confirm=True) xsize 310 background "#232a36" hover_background "#522b38" padding (20, 13) text_size 28 text_color "#f8fafc"

screen game_menu(title):
    tag menu
    key "game_menu" action Return()
    add "images/backgrounds/02_university_corridor.png"
    add Solid("#0c1420d4")
    use navigation
    frame:
        xpos 0.22 ypos 0.04 xsize 0.76 ysize 0.92
        background "#0e1726ee"
        padding (42, 32)
        vbox:
            xfill True
            spacing 20
            text title size 48 color "#ffffff"
            add Solid("#60a5fa38") xsize 1370 ysize 2
            transclude

screen save():
    tag menu
    use file_slots("Сохранить")

screen load():
    tag menu
    use file_slots("Загрузить")

screen file_slots(title):
    use game_menu(title):
        hbox:
            spacing 18
            yalign 0.5
            textbutton "‹" action FilePagePrevious() background "#1b2b42" hover_background "#2d486e" padding (22, 8) text_size 32 text_color "#ffffff"
            frame:
                background "#152133"
                padding (26, 10)
                text "Страница: [FilePageName(auto='Авто', quick='Быстрые')]" size 28 color "#e2e8f0"
            textbutton "›" action FilePageNext() background "#1b2b42" hover_background "#2d486e" padding (22, 8) text_size 32 text_color "#ffffff"

        grid 2 4:
            spacing 18
            for i in range(1, 9):
                button:
                    action FileAction(i)
                    xsize 665 ysize 152
                    background "#172538"
                    hover_background "#284163"
                    padding (24, 16)
                    vbox:
                        spacing 6
                        hbox:
                            xfill True
                            text "Ячейка [i]" size 30 color "#ffffff"
                            text FileTime(i, format="%d.%m.%Y %H:%M", empty="Пусто") size 24 color "#94a3b8" xalign 1.0 yalign 0.5
                        text FileSaveName(i) size 24 color "#93c5fd" xmaximum 610

screen preferences():
    tag menu
    use game_menu("Настройки"):
        hbox:
            spacing 36
            xfill True
            frame:
                background "#152133"
                padding (24, 20)
                xsize 430
                vbox:
                    spacing 12
                    text "Экран" size 30 color "#93c5fd"
                    textbutton "Оконный" action Preference("display", "window") xsize 380 background "#1c2d42" hover_background "#2c4666" selected_background "#2563eb" padding (20, 12) text_size 26 text_color "#e2e8f0" text_selected_color "#ffffff"
                    textbutton "Полный экран" action Preference("display", "fullscreen") xsize 380 background "#1c2d42" hover_background "#2c4666" selected_background "#2563eb" padding (20, 12) text_size 26 text_color "#e2e8f0" text_selected_color "#ffffff"

            frame:
                background "#152133"
                padding (24, 20)
                xsize 430
                vbox:
                    spacing 12
                    text "Пропуск" size 30 color "#93c5fd"
                    textbutton "Непрочитанный текст" action Preference("skip", "toggle") xsize 380 background "#1c2d42" hover_background "#2c4666" selected_background "#2563eb" padding (20, 12) text_size 26 text_color "#e2e8f0" text_selected_color "#ffffff"
                    textbutton "После выборов" action Preference("after choices", "toggle") xsize 380 background "#1c2d42" hover_background "#2c4666" selected_background "#2563eb" padding (20, 12) text_size 26 text_color "#e2e8f0" text_selected_color "#ffffff"

            frame:
                background "#152133"
                padding (24, 20)
                xsize 430
                vbox:
                    spacing 12
                    text "Звук" size 30 color "#93c5fd"
                    textbutton "Выключить всё" action Preference("all mute", "toggle") xsize 380 background "#1c2d42" hover_background "#2c4666" selected_background "#b91c1c" padding (20, 12) text_size 26 text_color "#e2e8f0" text_selected_color "#ffffff"
                    null height 48

        null height 6
        hbox:
            spacing 44
            frame:
                background "#152133"
                padding (26, 22)
                xsize 660
                vbox:
                    spacing 14
                    text "Громкость музыки" size 28 color "#f8fafc"
                    bar:
                        value Preference("music volume")
                        xsize 600 ysize 24
                        left_bar Solid("#3b82f6")
                        right_bar Solid("#0f172a")
                        thumb Solid("#e2e8f0")
                        thumb_offset 6
            frame:
                background "#152133"
                padding (26, 22)
                xsize 660
                vbox:
                    spacing 14
                    text "Громкость звуков" size 28 color "#f8fafc"
                    bar:
                        value Preference("sound volume")
                        xsize 600 ysize 24
                        left_bar Solid("#3b82f6")
                        right_bar Solid("#0f172a")
                        thumb Solid("#e2e8f0")
                        thumb_offset 6

        hbox:
            spacing 44
            frame:
                background "#152133"
                padding (26, 22)
                xsize 660
                vbox:
                    spacing 14
                    text "Скорость текста" size 28 color "#f8fafc"
                    bar:
                        value Preference("text speed")
                        xsize 600 ysize 24
                        left_bar Solid("#60a5fa")
                        right_bar Solid("#0f172a")
                        thumb Solid("#e2e8f0")
                        thumb_offset 6
            frame:
                background "#152133"
                padding (26, 22)
                xsize 660
                vbox:
                    spacing 14
                    text "Задержка авточтения" size 28 color "#f8fafc"
                    bar:
                        value Preference("auto-forward time")
                        xsize 600 ysize 24
                        left_bar Solid("#60a5fa")
                        right_bar Solid("#0f172a")
                        thumb Solid("#e2e8f0")
                        thumb_offset 6

screen history():
    tag menu
    default history_page = 0
    $ history_end = max(0, len(_history_list) - history_page * 5)
    $ history_start = max(0, history_end - 5)
    use game_menu("История"):
        hbox:
            spacing 20
            textbutton "← Ранее":
                action SetScreenVariable("history_page", history_page + 1)
                sensitive history_start > 0
                background "#1b2b42"
                hover_background "#2d486e"
                insensitive_background "#131c29"
                padding (24, 10)
                text_size 26
                text_color "#ffffff"
                text_insensitive_color "#475569"
            textbutton "Позже →":
                action SetScreenVariable("history_page", history_page - 1)
                sensitive history_page > 0
                background "#1b2b42"
                hover_background "#2d486e"
                insensitive_background "#131c29"
                padding (24, 10)
                text_size 26
                text_color "#ffffff"
                text_insensitive_color "#475569"

        vbox:
            spacing 14
            xfill True
            for h in _history_list[history_start:history_end]:
                frame:
                    background "#152133"
                    padding (24, 14)
                    xfill True
                    vbox:
                        spacing 6
                        if h.who:
                            text h.who size 28 color "#93c5fd"
                        text h.what size 26 substitute False color "#f1f5f9" xmaximum 1310
            if not _history_list:
                frame:
                    background "#152133"
                    padding (28, 24)
                    xfill True
                    text "История пока пуста." size 28 color "#94a3b8"

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    add Solid("#000000b8")
    frame:
        xalign 0.5 yalign 0.5
        xsize 900
        padding (48, 42)
        background "#121e2ef5"
        vbox:
            spacing 32
            xfill True
            text message xmaximum 800 size 32 color "#ffffff" xalign 0.5 text_align 0.5
            hbox:
                spacing 44 xalign 0.5
                textbutton "Да" action yes_action xsize 200 background "#1e40af" hover_background "#2563eb" padding (28, 14) text_size 30 text_xalign 0.5 text_color "#ffffff"
                textbutton "Нет" action no_action xsize 200 background "#2a3647" hover_background "#3e5069" padding (28, 14) text_size 30 text_xalign 0.5 text_color "#ffffff"
    key "game_menu" action no_action

screen notify(message):
    zorder 100
    frame at location_slide_in:
        xalign 0.5 yalign 0.06 background "#152132ee" padding (30, 14)
        text message size 30 color "#ffffff"
    timer 3.0 action Hide("notify")

screen skip_indicator():
    zorder 100
    text "Пропуск →" xalign 0.97 yalign 0.11 size 28 color "#93c5fd"
