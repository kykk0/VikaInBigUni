# Пользовательский интерфейс: диалоги, меню, Галерея, Отношения, настройки звука, сохранения и история

screen say(who, what):
    window at window_fade_in:
        id "window"
        xalign 0.5 yalign 1.0 xfill True ysize 355
        background "#0d1521e8"
        padding (0, 0)
        add Solid("#60a5fa55") xsize 1920 ysize 3 ypos 0
        vbox:
            xpos 0.06 ypos 34 xmaximum 0.88 spacing 18
            if who is not None:
                text who id "who" size 44 outlines [(2, "#00000099", 0, 0)]
            text what id "what" size 40 line_spacing 6 outlines [(1, "#00000088", 0, 0)]

screen choice(items):
    vbox:
        xalign 0.5 yalign 0.44 spacing 20
        for idx, item in enumerate(items):
            textbutton item.caption at choice_pop_in(idx * 0.06):
                action item.action
                xminimum 940
                background "#131f30ee"
                hover_background "#2b466b"
                padding (34, 20)
                text_size 34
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
            textbutton "Назад" action Rollback() text_size 25 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "История" action ShowMenu("history") text_size 25 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "Отношения" action ShowMenu("relationships") text_size 25 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "Пропуск" action Skip() alternate Skip(fast=True, confirm=True) text_size 25 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "Авто" action Preference("auto-forward", "toggle") text_size 25 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "Сохранить" action ShowMenu("save") text_size 25 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "Загрузить" action ShowMenu("load") text_size 25 text_color "#cbd5e1" text_hover_color "#ffffff"
            textbutton "Настройки" action ShowMenu("preferences") text_size 25 text_color "#cbd5e1" text_hover_color "#ffffff"

init python:
    config.overlay_screens.append("quick_menu")
    config.overlay_screens.append("ambient_particles")

default quick_menu = True

screen main_menu():
    tag menu
    add "images/backgrounds/01_university_exterior.png" at bg_ken_burns
    add Solid("#0c14209c")
    add "images/ui/leaf_gold.png" at leaf_drift(0.14, -0.08, 0.22, 11.0, 0.0, 0.72)
    add "images/ui/leaf_amber.png" at leaf_drift(0.45, -0.10, 0.20, 12.5, 2.5, 0.62)
    add "images/ui/leaf_gold.png" at leaf_drift(0.76, -0.07, 0.18, 10.2, 4.8, 0.66)

    frame:
        xalign 0.5 yalign 0.48
        background "#0d1624d8"
        padding (80, 56)
        vbox:
            xalign 0.5 spacing 24
            text "Вика в большом университете" size 68 color "#ffffff" xalign 0.5 outlines [(3, "#000000aa", 0, 0)]
            text "Демоверсия [config.version] · до призыва" size 32 color "#cbd5e1" xalign 0.5
            null height 14
            textbutton "Начать" action Start() xalign 0.5 xminimum 440 background "#1e3a5f" hover_background "#2d5991" padding (28, 16) text_size 34 text_xalign 0.5
            textbutton "Загрузить" action ShowMenu("load") xalign 0.5 xminimum 440 background "#192b45" hover_background "#2a4770" padding (28, 16) text_size 34 text_xalign 0.5
            textbutton "Галерея" action ShowMenu("gallery") xalign 0.5 xminimum 440 background "#192b45" hover_background "#2a4770" padding (28, 16) text_size 34 text_xalign 0.5
            textbutton "Настройки" action ShowMenu("preferences") xalign 0.5 xminimum 440 background "#192b45" hover_background "#2a4770" padding (28, 16) text_size 34 text_xalign 0.5
            textbutton "Выход" action Quit(confirm=not main_menu) xalign 0.5 xminimum 440 background "#232a36" hover_background "#4a2c38" padding (28, 16) text_size 34 text_xalign 0.5

screen navigation():
    vbox:
        xalign 0.025 yalign 0.07 spacing 18
        textbutton "Вернуться" action Return() text_size 32
        textbutton "История" action ShowMenu("history") text_size 32
        textbutton "Отношения" action ShowMenu("relationships") sensitive not main_menu text_size 32
        textbutton "Галерея" action ShowMenu("gallery") text_size 32
        textbutton "Сохранить" action ShowMenu("save") sensitive not main_menu text_size 32
        textbutton "Загрузить" action ShowMenu("load") text_size 32
        textbutton "Настройки" action ShowMenu("preferences") text_size 32
        if not main_menu:
            textbutton "Главное меню" action MainMenu() text_size 32
        textbutton "Выход" action Quit(confirm=True) text_size 32

screen game_menu(title):
    tag menu
    key "game_menu" action Return()
    add "images/backgrounds/02_university_corridor.png"
    add Solid("#0c1420cc")
    use navigation
    frame:
        xpos 0.22 ypos 0.04 xsize 0.75 ysize 0.92
        background "#0e1726e8" padding (40, 34)
        vbox:
            xfill True
            spacing 24
            text title size 54 color "#ffffff"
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
            spacing 27
            textbutton "‹" action FilePagePrevious() text_size 38
            text "Страницы сохранений" size 34 yalign 0.5
            textbutton "›" action FilePageNext() text_size 38
        grid 2 4:
            spacing 18
            for i in range(1, 9):
                button:
                    action FileAction(i)
                    xsize 630 ysize 152
                    background "#1c2d42" hover_background "#2f4d70"
                    padding (20, 14)
                    vbox:
                        text "Ячейка [i]" size 32 color "#ffffff"
                        text FileTime(i, format="%d.%m.%Y %H:%M", empty="Пусто") size 26 color "#cbd5e1"
                        text FileSaveName(i) size 24 color "#93c5fd"

screen preferences():
    tag menu
    use game_menu("Настройки"):
        hbox:
            spacing 80
            vbox:
                spacing 14
                text "Экран" size 34 color "#93c5fd"
                textbutton "Оконный" action Preference("display", "window") text_size 28
                textbutton "Полный экран" action Preference("display", "fullscreen") text_size 28
            vbox:
                spacing 14
                text "Пропуск" size 34 color "#93c5fd"
                textbutton "Непрочитанный текст" action Preference("skip", "toggle") text_size 28
                textbutton "После выборов" action Preference("after choices", "toggle") text_size 28
            vbox:
                spacing 14
                text "Звук" size 34 color "#93c5fd"
                textbutton "Выключить всё" action Preference("all mute", "toggle") text_size 28
        hbox:
            spacing 60
            vbox:
                spacing 10
                text "Громкость музыки" size 32
                bar value Preference("music volume") xmaximum 580
            vbox:
                spacing 10
                text "Громкость звуков" size 32
                bar value Preference("sound volume") xmaximum 580
        hbox:
            spacing 60
            vbox:
                spacing 10
                text "Скорость текста" size 32
                bar value Preference("text speed") xmaximum 580
            vbox:
                spacing 10
                text "Задержка авточтения" size 32
                bar value Preference("auto-forward time") xmaximum 580

screen history():
    tag menu
    default history_page = 0
    $ history_end = max(0, len(_history_list) - history_page * 5)
    $ history_start = max(0, history_end - 5)
    use game_menu("История"):
        hbox:
            spacing 45
            textbutton "← Ранее" action SetScreenVariable("history_page", history_page + 1) sensitive history_start > 0 text_size 30
            textbutton "Позже →" action SetScreenVariable("history_page", history_page - 1) sensitive history_page > 0 text_size 30
        vbox:
            spacing 18
            for h in _history_list[history_start:history_end]:
                if h.who:
                    text h.who size 32 color "#93c5fd"
                text h.what size 30 substitute False color "#f1f5f9"
            if not _history_list:
                text "История пока пуста." size 32 color "#94a3b8"

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    add Solid("#000000b0")
    frame:
        xalign 0.5 yalign 0.5 padding (48, 42) background "#152233"
        vbox:
            spacing 34
            text message xmaximum 1100 size 34 color "#ffffff" xalign 0.5
            hbox:
                spacing 60 xalign 0.5
                textbutton "Да" action yes_action background "#1e40af" hover_background "#2563eb" padding (36, 14) text_size 32
                textbutton "Нет" action no_action background "#334155" hover_background "#475569" padding (36, 14) text_size 32
    key "game_menu" action no_action

screen notify(message):
    zorder 100
    frame at location_slide_in:
        xalign 0.5 yalign 0.06 background "#152132ee" padding (30, 15)
        text message size 32 color "#ffffff"
    timer 3.0 action Hide("notify")

screen skip_indicator():
    zorder 100
    text "Пропуск →" xalign 0.97 yalign 0.11 size 30 color "#93c5fd"
