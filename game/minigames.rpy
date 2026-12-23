# Пять тематических мини-игр, встроенных прямо в сцены новеллы

default minigame_map_won = False
default minigame_lab_won = False
default minigame_memory_won = False
default minigame_library_won = False
default minigame_clock_won = False

# =============================================================================
# МИНИ-ИГРА 1: «НАВИГАТОР ПО БАУМАНКЕ» (Сцена 1 — поиск аудитории 314-Ю)
# =============================================================================

init python:
    MAP_STAGES = [
        {
            "location": "1 этаж · Главный холл",
            "hint": "Подсказка: в расписании указано «Ауд. 314-Ю — 3 этаж, Южное крыло». Сначала нужно подняться к переходу.",
            "options": [
                ("Главная парадная лестница (вверх на 2 этаж)", True, "Отлично! Парадная лестница выводит прямо к большому переходу между крыльями."),
                ("Узкий проход в сторону буфета", False, "Пахнет свежей выпечкой, но учебных аудиторий в этой стороне нет."),
                ("Дверь с табличкой «Цоколь / Архив»", False, "Лестница уходит вниз в подвал — туда первокурсникам точно не нужно."),
            ],
        },
        {
            "location": "2 этаж · Развилка корпусов",
            "hint": "Подсказка: на схеме этажа Южное крыло находится за большим стеклянным переходом.",
            "options": [
                ("Северный коридор (ауд. 201–215)", False, "Номера начинаются с двойки и уводят в противоположную сторону корпуса."),
                ("Стеклянный переход → Южное крыло", True, "Верно! Переход выводит прямо в Южное крыло — указатели наконец совпадают."),
                ("Балкон актового зала", False, "Вид красивый, но лекция начнётся через пять минут!"),
            ],
        },
        {
            "location": "2 этаж · Южное крыло",
            "hint": "Подсказка: остаётся подняться на один пролёт выше — на третий этаж Южного крыла.",
            "options": [
                ("Коридор у кафедры теормеха", False, "Тупик! Старшекурсники у доски посмотрели на вас с искренним сочувствием."),
                ("Служебный лифт (по пропускам)", False, "Лифт не реагирует на студенческий пропуск — быстрее пойти пешком."),
                ("Южная лестница на 3 этаж", True, "Правильно! Вы поднялись на третий этаж Южного крыла."),
            ],
        },
        {
            "location": "3 этаж · Южный коридор",
            "hint": "Подсказка: нужна чётная аудитория 314-Ю — чётные номера идут вглубь коридора.",
            "options": [
                ("Нечётная сторона у входа (301–309)", False, "Здесь только нечётные номера — 314-я находится напротив и дальше."),
                ("Чётная сторона вглубь коридора (310 → 314-Ю)", True, "Успех! Табличка «314-Ю» нашлась ровно за две минуты до звонка!"),
                ("Обратный переход в Главный корпус", False, "Чуть не сделали круг и не вернулись туда, откуда начали!"),
            ],
        },
    ]

    class CampusMapState:
        def __init__(self):
            self.stage = 0
            self.attempts = 3
            self.feedback = "Выберите правильное направление на каждом участке маршрута."
            self.feedback_color = "#cbd5e1"
            self.done = False
            self.won = False

        def choose(self, idx):
            if self.done:
                return
            opt_text, is_correct, msg = MAP_STAGES[self.stage]["options"][idx]
            if is_correct:
                renpy.sound.play("audio/sfx/sfx_footsteps.wav")
                renpy.sound.play("audio/sfx/sfx_success.wav", channel="sound")
                self.feedback = msg
                self.feedback_color = "#86efac"
                self.stage += 1
                if self.stage >= len(MAP_STAGES):
                    self.done = True
                    self.won = True
            else:
                renpy.sound.play("audio/sfx/sfx_fail.wav")
                self.attempts -= 1
                self.feedback = msg
                self.feedback_color = "#fca5a5"
                if self.attempts <= 0:
                    self.done = True
                    self.won = False
            renpy.restart_interaction()

screen minigame_map_screen(st):
    modal True
    zorder 50

    add Solid("#090f18cc")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1480 ysize 860
        background "#121c2bf5"
        padding (48, 38)

        vbox:
            spacing 24
            xfill True

            hbox:
                xfill True
                vbox:
                    spacing 6
                    text "МИНИ-ИГРА · НАВИГАТОР ПО БАУМАНКЕ" size 26 color "#93c5fd"
                    text "Найдите дорогу к аудитории 314-Ю" size 46 color "#ffffff"
                hbox:
                    xalign 1.0 yalign 0.5 spacing 24
                    text "Попытки: [st.attempts] / 3" size 30 color ("#86efac" if st.attempts > 1 else "#fca5a5") yalign 0.5
                    textbutton "Пропустить":
                        action Return("skipped")
                        background "#29384d"
                        hover_background "#415673"
                        padding (24, 12)
                        text_size 26

            hbox:
                spacing 16
                xalign 0.5
                for idx, label_txt in enumerate(["1. Холл", "2. Развилка", "3. Южное крыло", "4. Ауд. 314-Ю"]):
                    $ step_bg = "#1e6b45" if idx < st.stage else ("#2b5587" if idx == st.stage and not st.done else "#1d293a")
                    frame:
                        background step_bg
                        padding (22, 10)
                        text label_txt size 26 color "#ffffff"

            if not st.done:
                $ cur = MAP_STAGES[st.stage]
                frame:
                    background "#192638"
                    padding (28, 20)
                    xfill True
                    vbox:
                        spacing 8
                        text "Текущая точка: [cur['location']]" size 32 color "#fde68a"
                        text cur["hint"] size 28 color "#e2e8f0"

                vbox:
                    spacing 16
                    xfill True
                    for idx, opt in enumerate(cur["options"]):
                        textbutton opt[0]:
                            action Function(st.choose, idx)
                            xfill True
                            background "#1c2d42"
                            hover_background "#35557a"
                            padding (30, 20)
                            text_size 30
                            text_color "#f8fafc"

                frame:
                    background "#0d1520"
                    padding (24, 16)
                    xfill True
                    text st.feedback size 27 color st.feedback_color
            else:
                null height 25
                frame:
                    background ("#143829" if st.won else "#3b1d24")
                    padding (40, 36)
                    xfill True
                    vbox:
                        spacing 18
                        xalign 0.5
                        if st.won:
                            text "Маршрут найден!" size 48 color "#86efac" xalign 0.5
                            text st.feedback size 30 color "#ecfdf5" xalign 0.5 text_align 0.5
                        else:
                            text "Вы немного заблудились в переходах" size 44 color "#fca5a5" xalign 0.5
                            text "К счастью, мимо проходил старшекурсник и махнул в нужную сторону — вы успеваете в 314-Ю." size 29 color "#fef2f2" xalign 0.5 text_align 0.5
                        null height 10
                        hbox:
                            xalign 0.5 spacing 28
                            if not st.won:
                                textbutton "Попробовать ещё раз":
                                    action Return("retry")
                                    background "#334155"
                                    hover_background "#475569"
                                    padding (30, 16)
                                    text_size 30
                            textbutton "Продолжить":
                                action Return("won" if st.won else "lost")
                                background "#2563eb"
                                hover_background "#3b82f6"
                                padding (42, 16)
                                text_size 32

label minigame_campus_map:
    $ renpy.sound.play("audio/sfx/sfx_paper.wav")
    play music bgm_minigame fadeout 0.4 fadein 0.4
    label .loop:
        $ _map_state = CampusMapState()
        call screen minigame_map_screen(_map_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_map_won = True
    play music bgm_daily_life fadeout 0.4 fadein 0.4
    return


# =============================================================================
# МИНИ-ИГРА 2: «ЛАБОРАТОРНАЯ С ЮДЗИ: НАЙДИ ОШИБКУ» (Сцена 2 — практикум)
# =============================================================================

init python:
    LAB_TASKS = [
        {
            "title": "Блок 1 · Проверка исходных данных",
            "prompt": "Найдите строку с ошибочной единицей измерения в условии задачи:",
            "lines": [
                ("1. Начальная скорость v0 = 12 м/с", False, "Скорость в м/с — здесь всё корректно."),
                ("2. Ускорение свободного падения g = 9.8 м/с²", False, "Стандартное значение g, ошибки нет."),
                ("3. Время полёта t = 4.5 килограмма", True, "Верно! Время в килограммах — явная опечатка в исходных данных."),
                ("4. Высота платформы h = 2.0 м", False, "Высота в метрах указана правильно."),
            ],
        },
        {
            "title": "Блок 2 · Проверка алгоритма расчёта",
            "prompt": "Юдзи записал цикл суммы чисел от 1 до N. Найдите строку с багом:",
            "lines": [
                ("1. total = 0", False, "Инициализация аккумулятора нулём — верно."),
                ("2. for i in range(1, N + 1):", False, "Диапазон от 1 до N включительно — всё правильно."),
                ("3. total = i (вместо total += i)", True, "Точно! Значение перезаписывается вместо накопления суммы."),
                ("4. return total", False, "Возврат результата в конце функции корректен."),
            ],
        },
        {
            "title": "Блок 3 · Итоговая сверка ответа",
            "prompt": "В финальном отчёте перепутан знак в одном из равенств. Укажите ошибочное:",
            "lines": [
                ("1. 2^5 = 32", False, "Два в пятой степени действительно 32."),
                ("2. (a + b)^2 = a^2 + 2ab + b^2", False, "Формула квадрата суммы записана верно."),
                ("3. 15 * 4 - 10 = 50", False, "60 минус 10 равно 50 — всё чисто."),
                ("4. 100 / (5 * 2) = 40", True, "Отлично! 100 / 10 = 10, а не 40 — ошибка в конце найдена!"),
            ],
        },
    ]

    class YujiLabState:
        def __init__(self):
            self.step = 0
            self.mistakes = 0
            self.max_mistakes = 3
            self.feedback = "Кликните на строку с ошибкой в расчётах."
            self.feedback_color = "#cbd5e1"
            self.done = False
            self.won = False

        def pick(self, idx):
            if self.done:
                return
            _, is_bug, msg = LAB_TASKS[self.step]["lines"][idx]
            if is_bug:
                renpy.sound.play("audio/sfx/sfx_success.wav")
                self.feedback = msg
                self.feedback_color = "#86efac"
                self.step += 1
                if self.step >= len(LAB_TASKS):
                    self.done = True
                    self.won = True
            else:
                renpy.sound.play("audio/sfx/sfx_fail.wav")
                self.mistakes += 1
                self.feedback = msg
                self.feedback_color = "#fca5a5"
                if self.mistakes >= self.max_mistakes:
                    self.done = True
                    self.won = False
            renpy.restart_interaction()

screen minigame_lab_screen(st):
    modal True
    zorder 50

    add Solid("#090f18cc")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1480 ysize 860
        background "#101a29f5"
        padding (48, 38)

        vbox:
            spacing 22
            xfill True

            hbox:
                xfill True
                vbox:
                    spacing 6
                    text "МИНИ-ИГРА · ПРАКТИКУМ С ЮДЗИ" size 26 color "#a9c7eb"
                    text "Найдите ошибку в расчётах" size 46 color "#ffffff"
                hbox:
                    xalign 1.0 yalign 0.5 spacing 24
                    $ tries_left = st.max_mistakes - st.mistakes
                    text "Этап: [min(st.step + 1, 3)] / 3  ·  Запас ошибок: [tries_left]" size 28 color "#cbd5e1" yalign 0.5
                    textbutton "Пропустить":
                        action Return("skipped")
                        background "#29384d"
                        hover_background "#415673"
                        padding (24, 12)
                        text_size 26

            if not st.done:
                $ task = LAB_TASKS[st.step]
                frame:
                    background "#18263a"
                    padding (28, 20)
                    xfill True
                    vbox:
                        spacing 8
                        text task["title"] size 32 color "#fde68a"
                        text task["prompt"] size 28 color "#e2e8f0"

                vbox:
                    spacing 14
                    xfill True
                    for idx, line in enumerate(task["lines"]):
                        textbutton line[0]:
                            action Function(st.pick, idx)
                            xfill True
                            background "#162436"
                            hover_background "#2c496e"
                            padding (28, 18)
                            text_size 29
                            text_color "#f8fafc"

                frame:
                    background "#0b121d"
                    padding (24, 16)
                    xfill True
                    text st.feedback size 27 color st.feedback_color
            else:
                null height 28
                frame:
                    background ("#143829" if st.won else "#283347")
                    padding (40, 36)
                    xfill True
                    vbox:
                        spacing 18
                        xalign 0.5
                        if st.won:
                            text "Все три ошибки найдены!" size 48 color "#86efac" xalign 0.5
                            text "Юдзи одобрительно кивнул: работа готова к сдаче без единой помарки." size 30 color "#ecfdf5" xalign 0.5
                        else:
                            text "Задача проверена вместе с Юдзи" size 44 color "#fde68a" xalign 0.5
                            text "Юдзи помог доискать последнюю ошибку — работа всё равно зачтена." size 29 color "#f1f5f9" xalign 0.5
                        null height 10
                        hbox:
                            xalign 0.5 spacing 28
                            if not st.won:
                                textbutton "Попробовать ещё раз":
                                    action Return("retry")
                                    background "#334155"
                                    hover_background "#475569"
                                    padding (30, 16)
                                    text_size 28
                            textbutton "Продолжить":
                                action Return("won" if st.won else "lost")
                                background "#2563eb"
                                hover_background "#3b82f6"
                                padding (42, 16)
                                text_size 30

label minigame_yuji_lab:
    $ renpy.sound.play("audio/sfx/sfx_paper.wav")
    play music bgm_minigame fadeout 0.4 fadein 0.4
    label .loop:
        $ _lab_state = YujiLabState()
        call screen minigame_lab_screen(_lab_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_lab_won = True
            $ add_affinity("yuji", 1)
    play music bgm_daily_life fadeout 0.4 fadein 0.4
    return


# =============================================================================
# МИНИ-ИГРА 3: «БИТВА ПАМЯТИ С ДАРЬЕЙ» (Сцена 3 — мемори в столовой)
# =============================================================================

init python:
    import random

    MEMORY_CARDS_DEF = [
        ("vika", "Вика", "images/ui/card_vika.png"),
        ("yudzi", "Юдзи", "images/ui/card_yudzi.png"),
        ("darya", "Дарья", "images/ui/card_darya.png"),
        ("friend", "Друг детства", "images/ui/card_friend.png"),
        ("teacher", "Преподаватель", "images/ui/card_teacher.png"),
        ("freshman", "Первокурсник", "images/ui/card_freshman.png"),
    ]

    class MemoryGameState:
        def __init__(self):
            deck = []
            for key, title, img in MEMORY_CARDS_DEF:
                deck.append({"key": key, "title": title, "img": img, "revealed": False, "matched": False})
                deck.append({"key": key, "title": title, "img": img, "revealed": False, "matched": False})
            random.shuffle(deck)
            self.cards = deck
            self.first_idx = None
            self.second_idx = None
            self.locked = False
            self.moves = 0
            self.pairs = 0
            self.target_moves = 12
            self.status = "Откройте две одинаковые карточки. Цель Дарьи — уложиться в 12 ходов!"
            self.done = False
            self.won = False

        def flip(self, idx):
            if self.done or self.locked:
                return
            card = self.cards[idx]
            if card["revealed"] or card["matched"]:
                return
            card["revealed"] = True
            renpy.sound.play("audio/sfx/ui_click.wav")
            if self.first_idx is None:
                self.first_idx = idx
            else:
                self.second_idx = idx
                self.moves += 1
                c1 = self.cards[self.first_idx]
                c2 = self.cards[self.second_idx]
                if c1["key"] == c2["key"]:
                    c1["matched"] = True
                    c2["matched"] = True
                    self.pairs += 1
                    self.first_idx = None
                    self.second_idx = None
                    renpy.sound.play("audio/sfx/sfx_success.wav")
                    self.status = "Совпадение: {}! Осталось пар: {}.".format(c1["title"], 6 - self.pairs)
                    if self.pairs >= 6:
                        self.done = True
                        self.won = (self.moves <= self.target_moves)
                else:
                    self.locked = True
                    renpy.sound.play("audio/sfx/sfx_fail.wav")
                    self.status = "Не совпало — запоминайте расположение!"
            renpy.restart_interaction()

        def resolve_mismatch(self):
            if self.locked and self.first_idx is not None and self.second_idx is not None:
                self.cards[self.first_idx]["revealed"] = False
                self.cards[self.second_idx]["revealed"] = False
                self.first_idx = None
                self.second_idx = None
                self.locked = False
                renpy.restart_interaction()

screen minigame_memory_screen(st):
    modal True
    zorder 50

    if st.locked:
        timer 0.65 action Function(st.resolve_mismatch)

    add Solid("#090f18cc")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1520 ysize 960
        background "#121c2bf5"
        padding (44, 30)

        vbox:
            spacing 18
            xfill True

            hbox:
                xfill True
                vbox:
                    spacing 4
                    text "МИНИ-ИГРА · ВЫЗОВ ДАРЬИ В СТОЛОВОЙ" size 24 color "#f0cc8e"
                    text "Запомни всех в лицо" size 42 color "#ffffff"
                hbox:
                    xalign 1.0 yalign 0.5 spacing 28
                    text "Пары: [st.pairs] / 6" size 28 color "#86efac" yalign 0.5
                    text "Ходы: [st.moves] (рекорд Дарьи: [st.target_moves])" size 28 color ("#fde68a" if st.moves <= st.target_moves else "#fca5a5") yalign 0.5
                    textbutton "Пропустить":
                        action Return("skipped")
                        background "#29384d"
                        hover_background "#415673"
                        padding (22, 10)
                        text_size 24

            if not st.done:
                grid 4 3:
                    xalign 0.5
                    spacing 22
                    for idx, card in enumerate(st.cards):
                        $ is_open = card["revealed"] or card["matched"]
                        button:
                            xsize 230 ysize 225
                            background ("#1c4532" if card["matched"] else ("#22354f" if is_open else "#1a2638"))
                            hover_background ("#1c4532" if card["matched"] else ("#22354f" if is_open else "#2c415e"))
                            padding (10, 10)
                            action Function(st.flip, idx)
                            if is_open:
                                vbox:
                                    xalign 0.5 yalign 0.5 spacing 6
                                    add card["img"] xysize (156, 156) xalign 0.5
                                    text card["title"] size 22 color "#ffffff" xalign 0.5
                            else:
                                vbox:
                                    xalign 0.5 yalign 0.5 spacing 6
                                    text "?" size 72 color "#64748b" xalign 0.5
                                    text "Бауманка" size 20 color "#475569" xalign 0.5

                frame:
                    background "#0d1520"
                    padding (24, 14)
                    xfill True
                    text st.status size 26 color "#e2e8f0" xalign 0.5
            else:
                null height 40
                frame:
                    background ("#143829" if st.won else "#283347")
                    padding (44, 40)
                    xfill True
                    vbox:
                        spacing 18
                        xalign 0.5
                        if st.won:
                            text "Победа над Дарьей!" size 50 color "#86efac" xalign 0.5
                            text "Все 6 пар открыты за [st.moves] ходов — лучше рекорда Дарьи ([st.target_moves])!" size 30 color "#ecfdf5" xalign 0.5
                        else:
                            text "Все пары собраны!" size 48 color "#fde68a" xalign 0.5
                            text "Ушло [st.moves] ходов (у Дарьи было [st.target_moves]) — упорная ничья в первом раунде." size 30 color "#f1f5f9" xalign 0.5
                        null height 14
                        hbox:
                            xalign 0.5 spacing 28
                            textbutton "Сыграть ещё раз":
                                action Return("retry")
                                background "#334155"
                                hover_background "#475569"
                                padding (30, 16)
                                text_size 28
                            textbutton "Продолжить":
                                action Return("won" if st.won else "tie")
                                background "#2563eb"
                                hover_background "#3b82f6"
                                padding (42, 16)
                                text_size 30

label minigame_darya_memory:
    play music bgm_minigame fadeout 0.4 fadein 0.4
    label .loop:
        $ _mem_state = MemoryGameState()
        call screen minigame_memory_screen(_mem_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_memory_won = True
            $ add_affinity("darya", 1)
    play music bgm_daily_life fadeout 0.4 fadein 0.4
    return


# =============================================================================
# МИНИ-ИГРА 4: «ПОИСК КНИГ В БИБЛИОТЕКЕ» (Сцена 5 — читальный зал)
# =============================================================================

init python:
    LIBRARY_SHELVES = [
        ("Полка А1", "Высшая математика", False, "Том по матанализу — пригодится позже, но сейчас нужно другое."),
        ("Полка А2", "Теоретическая механика", True, "Нашли первый нужный том! Закладка точно на нужной теме."),
        ("Полка А3", "Справочник ГОСТов", False, "Огромный справочник по черчению — тяжеловат для нашей задачи."),
        ("Полка Б1", "История физики", False, "Интересные очерки, но в списке задания этой книги нет."),
        ("Полка Б2", "Алгоритмы и графы", True, "Отлично! Второй нужный учебник прямо на средней полке."),
        ("Полка Б3", "Лабораторный практикум 1998", False, "Слишком старое издание — страницы рассыпаются."),
        ("Полка В1", "Студенческая газета", False, "Заметка про столовую и расписание кружков."),
        ("Полка В2", "Английский технический", False, "Словарь терминов — сегодня не нужен."),
        ("Полка В3", "Архив истории кампуса", True, "Есть! Третья папка — внутри даже упоминаются старые легенды студсовета."),
    ]

    class LibrarySearchState:
        def __init__(self):
            self.checked = set()
            self.found = 0
            self.checks_left = 6
            self.feedback = "Найдите 3 нужных издания: Механика, Алгоритмы и Архив кампуса."
            self.feedback_color = "#cbd5e1"
            self.done = False
            self.won = False

        def inspect(self, idx):
            if self.done or idx in self.checked:
                return
            self.checked.add(idx)
            self.checks_left -= 1
            renpy.sound.play("audio/sfx/sfx_page_turn.wav")
            _, title, is_target, msg = LIBRARY_SHELVES[idx]
            if is_target:
                self.found += 1
                renpy.sound.play("audio/sfx/sfx_success.wav")
                self.feedback = "{} — {}".format(title, msg)
                self.feedback_color = "#86efac"
                if self.found >= 3:
                    self.done = True
                    self.won = True
            else:
                renpy.sound.play("audio/sfx/sfx_fail.wav")
                self.feedback = "{} — {}".format(title, msg)
                self.feedback_color = "#fde68a"
                if self.checks_left <= 0:
                    self.done = True
                    self.won = False
            renpy.restart_interaction()

screen minigame_library_screen(st):
    modal True
    zorder 50

    add Solid("#090f18cc")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1500 ysize 880
        background "#121a26f5"
        padding (46, 34)

        vbox:
            spacing 20
            xfill True

            hbox:
                xfill True
                vbox:
                    spacing 4
                    text "МИНИ-ИГРА · ЧИТАЛЬНЫЙ ЗАЛ БИБЛИОТЕКИ" size 25 color "#bde0a8"
                    text "Найдите 3 книги для задания" size 44 color "#ffffff"
                hbox:
                    xalign 1.0 yalign 0.5 spacing 26
                    text "Найдено: [st.found] / 3" size 28 color "#86efac" yalign 0.5
                    text "Попыток: [st.checks_left]" size 28 color ("#fde68a" if st.checks_left > 2 else "#fca5a5") yalign 0.5
                    textbutton "Пропустить":
                        action Return("skipped")
                        background "#29384d"
                        hover_background "#415673"
                        padding (22, 10)
                        text_size 25

            if not st.done:
                grid 3 3:
                    xalign 0.5
                    spacing 18
                    for idx, shelf in enumerate(LIBRARY_SHELVES):
                        $ code, title, is_target, _ = shelf
                        $ was_checked = idx in st.checked
                        $ btn_bg = ("#1a4d36" if (was_checked and is_target) else ("#262c38" if was_checked else "#1d2b40"))
                        button:
                            xsize 430 ysize 150
                            background btn_bg
                            hover_background (btn_bg if was_checked else "#2e4669")
                            padding (22, 16)
                            action Function(st.inspect, idx)
                            vbox:
                                spacing 8
                                text code size 24 color "#93c5fd"
                                text title size 28 color ("#86efac" if (was_checked and is_target) else ("#64748b" if was_checked else "#f8fafc"))

                frame:
                    background "#0b111c"
                    padding (24, 16)
                    xfill True
                    text st.feedback size 26 color st.feedback_color xalign 0.5
            else:
                null height 30
                frame:
                    background ("#143829" if st.won else "#283347")
                    padding (40, 36)
                    xfill True
                    vbox:
                        spacing 18
                        xalign 0.5
                        if st.won:
                            text "Все материалы собраны!" size 48 color "#86efac" xalign 0.5
                            text "Вы быстро нашли нужные тома, и в запасе даже осталось время поболтать." size 30 color "#ecfdf5" xalign 0.5
                        else:
                            text "Нужный раздел найден с подсказкой друга" size 44 color "#fde68a" xalign 0.5
                            text "Друг детства заметил нужный стеллаж у окна и помог собрать оставшиеся книги." size 29 color "#f1f5f9" xalign 0.5
                        null height 10
                        hbox:
                            xalign 0.5 spacing 28
                            if not st.won:
                                textbutton "Поискать ещё раз":
                                    action Return("retry")
                                    background "#334155"
                                    hover_background "#475569"
                                    padding (30, 16)
                                    text_size 28
                            textbutton "Продолжить":
                                action Return("won" if st.won else "lost")
                                background "#2563eb"
                                hover_background "#3b82f6"
                                padding (42, 16)
                                text_size 30

label minigame_library_search:
    $ renpy.sound.play("audio/sfx/sfx_page_turn.wav")
    play music bgm_minigame fadeout 0.4 fadein 0.4
    label .loop:
        $ _lib_state = LibrarySearchState()
        call screen minigame_library_screen(_lib_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_library_won = True
            $ add_affinity("friend", 1)
    play music bgm_daily_life fadeout 0.4 fadein 0.4
    return


# =============================================================================
# МИНИ-ИГРА 5: «СБОЙ ВРЕМЕНИ» (Сцена 6 — калибровка аномальных часов)
# =============================================================================

init python:
    class ClockAnomalyState:
        def __init__(self):
            self.ring = 1
            self.total_rings = 3
            self.pos = 0.08
            self.direction = 1
            self.charges = 5
            self.done = False
            self.won = False
            self.feedback = "Остановите бегунок внутри золотой зоны времени (Пробел или клик)."
            self.feedback_color = "#cbd5e1"

        def speed(self):
            return 0.020 + (self.ring - 1) * 0.008

        def zone(self):
            if self.ring == 1:
                return (0.37, 0.63)
            elif self.ring == 2:
                return (0.39, 0.61)
            return (0.41, 0.59)

        def tick(self):
            if self.done:
                return
            self.pos += self.direction * self.speed()
            if self.pos >= 0.96:
                self.pos = 0.96
                self.direction = -1
            elif self.pos <= 0.04:
                self.pos = 0.04
                self.direction = 1
            renpy.restart_interaction()

        def lock_in(self):
            if self.done:
                return
            z_low, z_high = self.zone()
            if z_low <= self.pos <= z_high:
                renpy.sound.play("audio/sfx/sfx_success.wav")
                if self.ring >= self.total_rings:
                    self.done = True
                    self.won = True
                    renpy.sound.play("audio/sfx/sfx_anomaly.wav")
                    self.feedback = "Стрелки замерли! Под пылью на табличке проступает старая эмблема кружка."
                    self.feedback_color = "#86efac"
                else:
                    self.ring += 1
                    self.pos = 0.08
                    self.direction = 1
                    self.feedback = "Контур {} синхронизирован! Темп ускоряется...".format(self.ring - 1)
                    self.feedback_color = "#93c5fd"
            else:
                renpy.sound.play("audio/sfx/sfx_fail.wav")
                self.charges -= 1
                self.feedback = "Мимо! Дата на циферблате снова скакнула."
                self.feedback_color = "#fca5a5"
                if self.charges <= 0:
                    self.done = True
                    self.won = False
                    self.feedback = "Часы резко остановились сами, оставив слабый отблеск на старой табличке."
            renpy.restart_interaction()

screen minigame_clock_screen(st):
    modal True
    zorder 50

    if not st.done:
        timer 0.025 repeat True action Function(st.tick)
        key "K_SPACE" action Function(st.lock_in)
        key "K_RETURN" action Function(st.lock_in)

    add Solid("#070a14d8")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1400 ysize 780
        background "#101626f5"
        padding (48, 40)

        vbox:
            spacing 28
            xfill True

            hbox:
                xfill True
                vbox:
                    spacing 6
                    text "МИНИ-ИГРА · АНОМАЛИЯ СТАРОГО КРЫЛА" size 25 color "#93c5fd"
                    text "Синхронизация часов" size 46 color "#ffffff"
                hbox:
                    xalign 1.0 yalign 0.5 spacing 26
                    text "Стабильность: [st.charges] / 5" size 28 color ("#93c5fd" if st.charges > 2 else "#fca5a5") yalign 0.5
                    textbutton "Пропустить":
                        action Return("skipped")
                        background "#243047"
                        hover_background "#394b6e"
                        padding (22, 10)
                        text_size 25

            hbox:
                xalign 0.5 spacing 24
                for r_idx in range(1, 4):
                    $ done_r = (r_idx < st.ring) or st.won
                    $ cur_r = (r_idx == st.ring) and not st.done
                    frame:
                        background ("#175c3e" if done_r else ("#2d4a85" if cur_r else "#1b2436"))
                        padding (26, 12)
                        text "Контур [r_idx]" size 26 color "#ffffff"

            if not st.done:
                $ z_low, z_high = st.zone()
                $ track_w = 1180
                $ zone_x = int(z_low * track_w)
                $ zone_w = int((z_high - z_low) * track_w)
                $ needle_x = int(st.pos * track_w) - 10

                null height 14
                fixed:
                    xalign 0.5
                    xsize track_w ysize 110
                    add Solid("#1b2538") xsize track_w ysize 74 yalign 0.5
                    add Solid("#ca8a04cc") xpos zone_x xsize zone_w ysize 74 yalign 0.5
                    add Solid("#fde047") xpos (zone_x + zone_w // 2 - 2) xsize 4 ysize 74 yalign 0.5
                    add Solid("#38bdf8") xpos needle_x xsize 20 ysize 104 yalign 0.5

                textbutton "ЗАФИКСИРОВАТЬ (Пробел)":
                    action Function(st.lock_in)
                    xalign 0.5
                    background "#1d4ed8"
                    hover_background "#2563eb"
                    padding (60, 22)
                    text_size 34
                    text_color "#ffffff"

                frame:
                    background "#0b101d"
                    padding (24, 16)
                    xfill True
                    text st.feedback size 27 color st.feedback_color xalign 0.5
            else:
                null height 20
                frame:
                    background ("#143829" if st.won else "#2b2438")
                    padding (40, 34)
                    xfill True
                    vbox:
                        spacing 18
                        xalign 0.5
                        if st.won:
                            text "Время стабилизировано!" size 48 color "#86efac" xalign 0.5
                        else:
                            text "Аномалия затихла" size 46 color "#fde68a" xalign 0.5
                        text st.feedback size 29 color "#f1f5f9" xalign 0.5 text_align 0.5
                        null height 10
                        hbox:
                            xalign 0.5 spacing 28
                            if not st.won:
                                textbutton "Попробовать ещё раз":
                                    action Return("retry")
                                    background "#334155"
                                    hover_background "#475569"
                                    padding (30, 16)
                                    text_size 28
                            textbutton "Продолжить":
                                action Return("won" if st.won else "lost")
                                background "#2563eb"
                                hover_background "#3b82f6"
                                padding (42, 16)
                                text_size 30

label minigame_clock_anomaly:
    $ renpy.sound.play("audio/sfx/sfx_clock_tick.wav")
    label .loop:
        $ _clk_state = ClockAnomalyState()
        call screen minigame_clock_screen(_clk_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_clock_won = True
            $ add_mystery(1)
    return
