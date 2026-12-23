# Три тематические мини-игры + хаб мини-игр для главного меню

default minigame_map_won = False
default minigame_memory_won = False
default minigame_clock_won = False

# =============================================================================
# МИНИ-ИГРА 1: «НАВИГАТОР ПО БАУМАНКЕ» (Поиск аудитории 314-Ю)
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

            # Заголовок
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

            # Прогресс-цепочка маршрута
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

label minigame_campus_map(from_menu=False):
    $ renpy.sound.play("audio/sfx/sfx_paper.wav")
    play music bgm_minigame fadeout 0.4 fadein 0.4
    label .loop:
        $ _map_state = CampusMapState()
        call screen minigame_map_screen(_map_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_map_won = True
    if from_menu:
        play music bgm_campus_morning fadeout 0.4 fadein 0.4
        return
    play music bgm_daily_life fadeout 0.4 fadein 0.4
    return


# =============================================================================
# МИНИ-ИГРА 2: «БИТВА ПАМЯТИ С ДАРЬЕЙ» (Мемори на имена одногруппников)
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

label minigame_darya_memory(from_menu=False):
    play music bgm_minigame fadeout 0.4 fadein 0.4
    label .loop:
        $ _mem_state = MemoryGameState()
        call screen minigame_memory_screen(_mem_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_memory_won = True
    if from_menu:
        play music bgm_campus_morning fadeout 0.4 fadein 0.4
        return
    play music bgm_daily_life fadeout 0.4 fadein 0.4
    return


# =============================================================================
# МИНИ-ИГРА 3: «СБОЙ ВРЕМЕНИ» (Калибровка аномальных часов в Старом крыле)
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
                    # Подложка трека
                    add Solid("#1b2538") xsize track_w ysize 74 yalign 0.5
                    # Золотая целевая зона
                    add Solid("#ca8a04cc") xpos zone_x xsize zone_w ysize 74 yalign 0.5
                    add Solid("#fde047") xpos (zone_x + zone_w // 2 - 2) xsize 4 ysize 74 yalign 0.5
                    # Движущаяся стрелка-бегунок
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

label minigame_clock_anomaly(from_menu=False):
    $ renpy.sound.play("audio/sfx/sfx_clock_tick.wav")
    label .loop:
        $ _clk_state = ClockAnomalyState()
        call screen minigame_clock_screen(_clk_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_clock_won = True
    return


# =============================================================================
# ХАБ МИНИ-ИГР ИЗ ГЛАВНОГО МЕНЮ (АРКАДА)
# =============================================================================

label play_arcade_map:
    scene bg university_corridor with fade_scene
    call minigame_campus_map(from_menu=True)
    return

label play_arcade_memory:
    scene bg cafeteria with fade_scene
    call minigame_darya_memory(from_menu=True)
    return

label play_arcade_clock:
    scene bg old_wing with fade_scene
    play music bgm_mystery_wing fadeout 0.4 fadein 0.4
    call minigame_clock_anomaly(from_menu=True)
    play music bgm_campus_morning fadeout 0.4 fadein 0.4
    return

screen minigames_hub():
    tag menu
    use game_menu("Мини-игры"):
        text "Запустите любую мини-игру отдельно или пройдите их по ходу сюжета." size 30 color "#cbd5e1"
        null height 6
        vbox:
            spacing 24
            frame:
                background "#1b283b"
                padding (28, 22)
                xfill True
                hbox:
                    xfill True
                    vbox:
                        spacing 6
                        text "1. Навигатор по Бауманке" size 34 color "#fde68a"
                        text "Проведите первокурсника к аудитории 314-Ю по переходам и этажам." size 25 color "#cbd5e1"
                    textbutton "Играть":
                        action Start("play_arcade_map")
                        xalign 1.0 yalign 0.5
                        background "#2563eb"
                        hover_background "#3b82f6"
                        padding (34, 14)
                        text_size 28
            frame:
                background "#1b283b"
                padding (28, 22)
                xfill True
                hbox:
                    xfill True
                    vbox:
                        spacing 6
                        text "2. Битва памяти с Дарьей" size 34 color "#f5bfd0"
                        text "Мемори на имена одногруппников — побейте рекорд Дарьи в 12 ходов." size 25 color "#cbd5e1"
                    textbutton "Играть":
                        action Start("play_arcade_memory")
                        xalign 1.0 yalign 0.5
                        background "#2563eb"
                        hover_background "#3b82f6"
                        padding (34, 14)
                        text_size 28
            frame:
                background "#1b283b"
                padding (28, 22)
                xfill True
                hbox:
                    xfill True
                    vbox:
                        spacing 6
                        text "3. Сбой времени (Старое крыло)" size 34 color "#93c5fd"
                        text "Остановите три аномальных циферблата в золотой зоне." size 25 color "#cbd5e1"
                    textbutton "Играть":
                        action Start("play_arcade_clock")
                        xalign 1.0 yalign 0.5
                        background "#2563eb"
                        hover_background "#3b82f6"
                        padding (34, 14)
                        text_size 28
