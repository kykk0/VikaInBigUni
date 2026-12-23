screen say(who, what, portrait=None, emotion="neutral"):
    if portrait is not None:
        add "images/characters/{}_{}.png".format(portrait, emotion):
            xalign 0.5
            yoffset -20
            xysize (840, 1260)
            fit "contain"
    elif who is not None:
        add Placeholder("girl", text=who) xalign 0.5 yalign 1.0
    window:
        id "window"
        xalign 0.5 yalign 1.0 xfill True ysize 375
        background "#101820ed"
        vbox:
            xpos 0.06 ypos 38 xmaximum 0.88 spacing 21
            if who is not None:
                text who id "who" size 45
            text what id "what" size 42

screen choice(items):
    vbox:
        xalign 0.5 yalign 0.48 spacing 18
        for item in items:
            textbutton item.caption action item.action xminimum 900 background "#17212fee" hover_background "#495e75" padding (30, 18)

screen quick_menu():
    zorder 10
    if quick_menu:
        hbox:
            xalign 0.98 yalign 0.99 spacing 22
            textbutton "Назад" action Rollback() text_size 27
            textbutton "История" action ShowMenu("history") text_size 27
            textbutton "Пропуск" action Skip() alternate Skip(fast=True, confirm=True) text_size 27
            textbutton "Авто" action Preference("auto-forward", "toggle") text_size 27
            textbutton "Сохранить" action ShowMenu("save") text_size 27
            textbutton "Загрузить" action ShowMenu("load") text_size 27
            textbutton "Настройки" action ShowMenu("preferences") text_size 27

init python:
    config.overlay_screens.append("quick_menu")

default quick_menu = True

screen main_menu():
    tag menu
    add Solid("#253447")
    vbox:
        xalign 0.5 yalign 0.45 spacing 33
        text "Вика в большом университете" size 75 xalign 0.5
        text "Демоверсия [config.version] · до призыва" size 36 xalign 0.5
        textbutton "Начать" action Start() xalign 0.5
        textbutton "Загрузить" action ShowMenu("load") xalign 0.5
        textbutton "Настройки" action ShowMenu("preferences") xalign 0.5
        textbutton "Выход" action Quit(confirm=not main_menu) xalign 0.5

screen navigation():
    vbox:
        xalign 0.02 yalign 0.08 spacing 21
        textbutton "Вернуться" action Return()
        textbutton "История" action ShowMenu("history")
        textbutton "Сохранить" action ShowMenu("save") sensitive not main_menu
        textbutton "Загрузить" action ShowMenu("load")
        textbutton "Настройки" action ShowMenu("preferences")
        if not main_menu:
            textbutton "Главное меню" action MainMenu()
        textbutton "Выход" action Quit(confirm=True)

screen game_menu(title):
    tag menu
    key "game_menu" action Return()
    add Solid("#202c39")
    use navigation
    frame:
        xpos 0.22 ypos 0.04 xsize 0.75 ysize 0.9
        background "#101820dd" padding (36, 33)
        vbox:
            xfill True
            spacing 27
            text title size 57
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
            textbutton "‹" action FilePagePrevious()
            text "Страницы сохранений" size 36
            textbutton "›" action FilePageNext()
        grid 2 4:
            spacing 18
            for i in range(1, 9):
                button:
                    action FileAction(i)
                    xsize 630 ysize 158
                    background "#34465b" hover_background "#526c87"
                    vbox:
                        text "Ячейка [i]" size 33
                        text FileTime(i, format="%d.%m.%Y %H:%M", empty="Пусто") size 28
                        text FileSaveName(i) size 27

screen preferences():
    tag menu
    use game_menu("Настройки"):
        hbox:
            spacing 90
            vbox:
                spacing 15
                text "Экран" size 38
                textbutton "Оконный" action Preference("display", "window")
                textbutton "Полный экран" action Preference("display", "fullscreen")
            vbox:
                spacing 15
                text "Пропуск" size 38
                textbutton "Непрочитанный текст" action Preference("skip", "toggle")
                textbutton "После выборов" action Preference("after choices", "toggle")
        text "Скорость текста" size 38
        bar value Preference("text speed") xmaximum 900
        text "Задержка автоматического чтения" size 38
        bar value Preference("auto-forward time") xmaximum 900

screen history():
    tag menu
    default history_page = 0
    $ history_end = max(0, len(_history_list) - history_page * 5)
    $ history_start = max(0, history_end - 5)
    use game_menu("История"):
        hbox:
            spacing 45
            textbutton "← Ранее" action SetScreenVariable("history_page", history_page + 1) sensitive history_start > 0
            textbutton "Позже →" action SetScreenVariable("history_page", history_page - 1) sensitive history_page > 0
        vbox:
            spacing 21
            for h in _history_list[history_start:history_end]:
                if h.who:
                    text h.who size 34
                text h.what size 33 substitute False
            if not _history_list:
                text "История пока пуста." size 33

screen confirm(message, yes_action, no_action):
    modal True
    zorder 200
    add Solid("#000a")
    frame:
        xalign 0.5 yalign 0.5 padding (45, 45) background "#263647"
        vbox:
            spacing 38
            text message xmaximum 1200
            hbox:
                spacing 75 xalign 0.5
                textbutton "Да" action yes_action
                textbutton "Нет" action no_action
    key "game_menu" action no_action

screen notify(message):
    zorder 100
    frame:
        xalign 0.5 yalign 0.06 background "#152132ee" padding (30, 15)
        text message size 33
    timer 3.0 action Hide("notify")

screen skip_indicator():
    zorder 100
    text "Пропуск →" xalign 0.98 yalign 0.09 size 33
