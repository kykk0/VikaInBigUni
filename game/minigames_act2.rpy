# Четыре новые мини-игры для Актов II–IV и финалов (разные жанры и механики!)
# 6. «Огненный пенальти» — 3-полосный рефлекс-блок против Калины
# 7. «Пролом устава» — перекрёстный допрос и поиск противоречия (Лансер)
# 8. «Временная матрица» — головоломка Lights-Out 3x3 на базе Unknown
# 9. «Протокол 2013» — дедуктивный шифр (Mastermind) у Святого тубуса

default minigame_duel_won = False
default minigame_debate_won = False
default minigame_matrix_won = False
default minigame_cipher_won = False

# =============================================================================
# 6. «ОГНЕННЫЙ ПЕНАЛЬТИ» (3-полосное парирование ударов Берсерка Калины)
# =============================================================================

init python:
    import random

    class KalinaDuelState:
        def __init__(self, rounds=5):
            self.total_rounds = rounds
            self.round = 1
            self.hits = 0
            self.hp = 3
            self.lane = random.randint(0, 2)  # 0=left, 1=center, 2=right
            self.time_max = 1.65
            self.time_left = self.time_max
            self.feedback = "Калина замахивается! Отразите удар в подсвеченном секторе (A / S / D или клик)."
            self.feedback_color = "#fde68a"
            self.done = False
            self.won = False

        def next_volley(self):
            self.round += 1
            if self.round > self.total_rounds:
                self.done = True
                self.won = (self.hits >= 3)
                return
            self.lane = random.randint(0, 2)
            self.time_max = max(0.95, 1.65 - (self.round - 1) * 0.14)
            self.time_left = self.time_max

        def tick(self):
            if self.done:
                return
            self.time_left -= 0.05
            if self.time_left <= 0.0:
                renpy.sound.play("audio/sfx/sfx_door_thud.wav")
                self.hp -= 1
                self.feedback = "Слишком медленно! Огненный мяч пробил блок!"
                self.feedback_color = "#fca5a5"
                if self.hp <= 0:
                    self.done = True
                    self.won = False
                else:
                    self.next_volley()
            renpy.restart_interaction()

        def parry(self, chosen_lane):
            if self.done:
                return
            if chosen_lane == self.lane:
                renpy.sound.play("audio/sfx/sfx_success.wav")
                self.hits += 1
                self.feedback = "Идеальное парирование! Искры разлетаются от клинка!"
                self.feedback_color = "#86efac"
                self.next_volley()
            else:
                renpy.sound.play("audio/sfx/sfx_fail.wav")
                self.hp -= 1
                self.feedback = "Не тот сектор! Калина прорвался с фланга!"
                self.feedback_color = "#fca5a5"
                if self.hp <= 0:
                    self.done = True
                    self.won = False
                else:
                    self.next_volley()
            renpy.restart_interaction()

screen minigame_duel_screen(st):
    modal True
    zorder 50

    if not st.done:
        timer 0.05 repeat True action Function(st.tick)
        key "K_a" action Function(st.parry, 0)
        key "K_LEFT" action Function(st.parry, 0)
        key "K_s" action Function(st.parry, 1)
        key "K_DOWN" action Function(st.parry, 1)
        key "K_d" action Function(st.parry, 2)
        key "K_RIGHT" action Function(st.parry, 2)

    add Solid("#090b14d4")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1480 ysize 840
        background "#121826f5"
        padding (44, 34)

        vbox:
            spacing 22
            xfill True

            hbox:
                xfill True
                text "Огненный пенальти · Бой с Калиной" size 42 color "#ffffff" yalign 0.5
                hbox:
                    xalign 1.0 yalign 0.5 spacing 24
                    text "Удар: [min(st.round, st.total_rounds)] / [st.total_rounds]" size 26 color "#fde68a" yalign 0.5
                    text "Защита: [st.hp] / 3" size 26 color ("#86efac" if st.hp > 1 else "#fca5a5") yalign 0.5
                    textbutton "Пропустить":
                        action Return("skipped")
                        background "#29384d"
                        hover_background "#415673"
                        padding (22, 10)
                        text_size 24

            if not st.done:
                # Шкала времени до удара
                vbox:
                    spacing 8
                    xfill True
                    text "Время на парирование:" size 24 color "#cbd5e1"
                    bar:
                        value StaticValue(max(0.0, st.time_left), st.time_max)
                        xsize 1390 ysize 22
                        left_bar Solid("#f97316")
                        right_bar Solid("#1e293b")

                # 3 тактических сектора поля
                hbox:
                    spacing 26
                    xalign 0.5
                    for l_idx, l_title, l_key in [(0, "ЛЕВЫЙ ФЛАНГ", "A / ←"), (1, "ЦЕНТР ПОЛЯ", "S / ↓"), (2, "ПРАВЫЙ ФЛАНГ", "D / →")]:
                        $ is_hot = (st.lane == l_idx)
                        button:
                            xsize 430 ysize 330
                            background ("#9a3412" if is_hot else "#182334")
                            hover_background ("#c2410c" if is_hot else "#24344d")
                            padding (24, 24)
                            action Function(st.parry, l_idx)
                            vbox:
                                xalign 0.5 yalign 0.5 spacing 16
                                text ("🔥 ОГНЕННЫЙ УДАР!" if is_hot else "Чисто") size 30 color ("#fef08a" if is_hot else "#64748b") xalign 0.5
                                text l_title size 32 color "#ffffff" xalign 0.5
                                frame:
                                    background "#0f172a99"
                                    padding (18, 8)
                                    xalign 0.5
                                    text l_key size 24 color "#cbd5e1"

                frame:
                    background "#0b111c"
                    padding (24, 14)
                    xfill True
                    text st.feedback size 25 color st.feedback_color xalign 0.5 xmaximum 1340
            else:
                null height 28
                frame:
                    background ("#143829" if st.won else "#3b1d24")
                    padding (40, 36)
                    xfill True
                    vbox:
                        spacing 18
                        xalign 0.5
                        if st.won:
                            text "Удары Калины отражены!" size 46 color "#86efac" xalign 0.5
                            text "Сейбер выдержал серию ([st.hits] из [st.total_rounds]) и сбил темп Берсерка!" size 28 color "#ecfdf5" xalign 0.5
                        else:
                            text "Скорость Берсерка пробила оборону" size 44 color "#fca5a5" xalign 0.5
                            text "Огненная серия отбросила Сейбера назад, но вы успели уйти из-под прямого удара." size 27 color "#fef2f2" xalign 0.5 text_align 0.5 xmaximum 1200
                        null height 10
                        hbox:
                            xalign 0.5 spacing 28
                            if not st.won:
                                textbutton "Повторить бой":
                                    action Return("retry")
                                    background "#334155"
                                    hover_background "#475569"
                                    padding (28, 14)
                                    text_size 28
                            textbutton "Продолжить":
                                action Return("won" if st.won else "lost")
                                background "#2563eb"
                                hover_background "#3b82f6"
                                padding (40, 14)
                                text_size 30

label minigame_kalina_duel(rounds=5):
    label .loop:
        $ _duel_state = KalinaDuelState(rounds=rounds)
        call screen minigame_duel_screen(_duel_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_duel_won = True
    return


# =============================================================================
# 7. «ПРОЛОМ УСТАВА» (Перекрёстный допрос Лансер в стиле Ace Attorney)
# =============================================================================

init python:
    LANCER_STATEMENTS = [
        "1. «В этом университете годы закрывали глаза на произвол, несправедливые зачёты и травлю слабых.»",
        "2. «Моё Копьё совета превращает справедливый устав в закон — пока вы внутри барьера, никто не может его нарушить.»",
        "3. «Принудительный порядок работает безотказно: он защищает каждого студента и никогда не обращается против тех, кто его создал.»",
        "4. «Когда я перепишу прошлое через тубус, университет наконец станет местом без единого конфликта.»",
    ]
    # Противоречие в заявлении #3 (индекс 2), опровергается уликой #2 (индекс 1 — «Ограничение Мастера»)
    LANCER_EVIDENCE = [
        ("Улика А: Слухи о Граните науки", "Студенческая байка про зверя ректората и прилежного отличника."),
        ("Улика Б: Приказ Копья против Мастера", "Барьер Лансер только что заблокировал выход и её собственному Мастеру, не дав ему возразить."),
        ("Улика В: Расписание старого крыла", "Пропавшая из электронного журнала пара в закрытой аудитории."),
    ]

    class LancerDebateState:
        def __init__(self):
            self.stmt_idx = 0
            self.selected_ev = 0
            self.tries = 3
            self.feedback = "Пролистайте 4 тезиса Лансер, выберите противоречащую улику и нажмите «ВОЗРАЗИТЬ!»."
            self.feedback_color = "#cbd5e1"
            self.done = False
            self.won = False

        def move_stmt(self, delta):
            if not self.done:
                self.stmt_idx = (self.stmt_idx + delta) % len(LANCER_STATEMENTS)
                renpy.sound.play("audio/sfx/ui_click.wav")
                renpy.restart_interaction()

        def select_ev(self, idx):
            if not self.done:
                self.selected_ev = idx
                renpy.sound.play("audio/sfx/ui_click.wav")
                renpy.restart_interaction()

        def object_now(self):
            if self.done:
                return
            if self.stmt_idx == 2 and self.selected_ev == 1:
                renpy.sound.play("audio/sfx/sfx_success.wav")
                renpy.sound.play("audio/sfx/sfx_anomaly.wav")
                self.done = True
                self.won = True
                self.feedback = "ПРОТИВОРЕЧИЕ ДОКАЗАНО! Устав Лансер связывает даже её собственного Мастера — барьер дал трещину!"
                self.feedback_color = "#86efac"
            else:
                renpy.sound.play("audio/sfx/sfx_fail.wav")
                self.tries -= 1
                if self.stmt_idx != 2:
                    self.feedback = "Лансер спокойно парирует: в этом конкретном тезисе формального противоречия нет. Проверьте другие фразы!"
                else:
                    self.feedback = "Тезис подозрительный, но выбранная улика его не опровергает. Подберите точный аргумент!"
                self.feedback_color = "#fca5a5"
                if self.tries <= 0:
                    self.done = True
                    self.won = False
            renpy.restart_interaction()

screen minigame_debate_screen(st):
    modal True
    zorder 50

    add Solid("#090f18d4")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1520 ysize 920
        background "#101828f5"
        padding (44, 32)

        vbox:
            spacing 18
            xfill True

            hbox:
                xfill True
                text "Пролом устава · Спор с Лансер" size 42 color "#ffffff" yalign 0.5
                hbox:
                    xalign 1.0 yalign 0.5 spacing 24
                    text "Попытки: [st.tries] / 3" size 26 color ("#86efac" if st.tries > 1 else "#fca5a5") yalign 0.5
                    textbutton "Пропустить":
                        action Return("skipped")
                        background "#29384d"
                        hover_background "#415673"
                        padding (22, 10)
                        text_size 24

            if not st.done:
                # Блок тезиса Лансер
                frame:
                    background "#192438"
                    padding (28, 22)
                    xfill True
                    vbox:
                        spacing 14
                        hbox:
                            xfill True
                            text "Тезис Лансер ([st.stmt_idx + 1] / 4)" size 26 color "#93c5fd" yalign 0.5
                            hbox:
                                xalign 1.0 spacing 14
                                textbutton "← Пред.":
                                    action Function(st.move_stmt, -1)
                                    background "#243550"
                                    hover_background "#37517a"
                                    padding (20, 8)
                                    text_size 24
                                textbutton "След. →":
                                    action Function(st.move_stmt, 1)
                                    background "#243550"
                                    hover_background "#37517a"
                                    padding (20, 8)
                                    text_size 24
                        text LANCER_STATEMENTS[st.stmt_idx] size 28 color "#ffffff" xmaximum 1370

                # Блок выбора улики
                text "Выберите улику для возражения:" size 25 color "#fde68a"
                vbox:
                    spacing 12
                    xfill True
                    for idx, ev in enumerate(LANCER_EVIDENCE):
                        $ is_sel = (st.selected_ev == idx)
                        button:
                            xsize 1432
                            background ("#23476e" if is_sel else "#162133")
                            hover_background ("#2d5887" if is_sel else "#22334d")
                            padding (24, 14)
                            action Function(st.select_ev, idx)
                            vbox:
                                spacing 4
                                text ev[0] size 26 color ("#fde68a" if is_sel else "#f8fafc") xmaximum 1380
                                text ev[1] size 22 color "#cbd5e1" xmaximum 1380

                hbox:
                    xalign 0.5
                    textbutton "ВОЗРАЗИТЬ!":
                        action Function(st.object_now)
                        background "#b91c1c"
                        hover_background "#dc2626"
                        padding (56, 16)
                        text_size 30
                        text_color "#ffffff"

                frame:
                    background "#0b111c"
                    padding (22, 12)
                    xfill True
                    text st.feedback size 24 color st.feedback_color xalign 0.5 xmaximum 1380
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
                            text "Барьер Копья совета дрогнул!" size 46 color "#86efac" xalign 0.5
                            text st.feedback size 28 color "#ecfdf5" xalign 0.5 text_align 0.5 xmaximum 1240
                        else:
                            text "Спор зашёл в тупик" size 44 color "#fde68a" xalign 0.5
                            text "Лансер отстояла формулировку, но друг детства сам потребовал снять барьер ради разговора." size 27 color "#f1f5f9" xalign 0.5 text_align 0.5 xmaximum 1240
                        null height 10
                        hbox:
                            xalign 0.5 spacing 28
                            if not st.won:
                                textbutton "Попробовать снова":
                                    action Return("retry")
                                    background "#334155"
                                    hover_background "#475569"
                                    padding (28, 14)
                                    text_size 28
                            textbutton "Продолжить":
                                action Return("won" if st.won else "lost")
                                background "#2563eb"
                                hover_background "#3b82f6"
                                padding (40, 14)
                                text_size 30

label minigame_lancer_debate:
    play music bgm_minigame fadeout 0.4 fadein 0.4
    label .loop:
        $ _deb_state = LancerDebateState()
        call screen minigame_debate_screen(_deb_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_debate_won = True
            $ add_affinity("friend", 1)
    return


# =============================================================================
# 8. «ВРЕМЕННАЯ МАТРИЦА» (Головоломка Lights-Out 3x3 на базе Сергея и Unknown)
# =============================================================================

init python:
    class UnknownMatrixState:
        def __init__(self):
            self.reset()

        def reset(self):
            # Начинаем со всех активных (True) и применяем 3 фиксированных клика -> гарантированно решается за 3 хода!
            # Клик по узлу переключает его и 4 ортогональных соседей.
            self.grid = [True] * 9
            for idx in (0, 4, 8):
                self._raw_toggle(idx)
            self.moves = 0
            self.max_moves = 12
            self.done = False
            self.won = False
            self.feedback = "Стабилизируйте все 9 узлов (переведите в золотой цвет). Клик переключает узел и соседей."
            self.feedback_color = "#cbd5e1"

        def _raw_toggle(self, idx):
            r, c = divmod(idx, 3)
            for dr, dc in [(0, 0), (-1, 0), (1, 0), (0, -1), (0, 1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < 3 and 0 <= nc < 3:
                    self.grid[nr * 3 + nc] = not self.grid[nr * 3 + nc]

        def click_cell(self, idx):
            if self.done:
                return
            self._raw_toggle(idx)
            self.moves += 1
            renpy.sound.play("audio/sfx/ui_click.wav")
            if all(self.grid):
                renpy.sound.play("audio/sfx/sfx_success.wav")
                renpy.sound.play("audio/sfx/sfx_anomaly.wav")
                self.done = True
                self.won = True
                self.feedback = "Временной контур стабилизирован за {} ходов! Утечка времени остановлена!".format(self.moves)
                self.feedback_color = "#86efac"
            elif self.moves >= self.max_moves:
                renpy.sound.play("audio/sfx/sfx_fail.wav")
                self.done = True
                self.won = False
                self.feedback = "Контур перегрузился — Анимечнику пришлось разрубить силовой кабель мечом!"
                self.feedback_color = "#fca5a5"
            renpy.restart_interaction()

screen minigame_matrix_screen(st):
    modal True
    zorder 50

    add Solid("#070914dc")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1400 ysize 880
        background "#101426f5"
        padding (44, 32)

        vbox:
            spacing 20
            xfill True

            hbox:
                xfill True
                text "Временная матрица Unknown" size 42 color "#d8b4fe" yalign 0.5
                hbox:
                    xalign 1.0 yalign 0.5 spacing 20
                    text "Ходы: [st.moves] / [st.max_moves]" size 26 color "#fde68a" yalign 0.5
                    textbutton "Сброс":
                        action Function(st.reset)
                        background "#2d3748"
                        hover_background "#4a5568"
                        padding (20, 10)
                        text_size 24
                    textbutton "Пропустить":
                        action Return("skipped")
                        background "#29384d"
                        hover_background "#415673"
                        padding (22, 10)
                        text_size 24

            if not st.done:
                grid 3 3:
                    xalign 0.5
                    spacing 18
                    for idx in range(9):
                        $ stable = st.grid[idx]
                        button:
                            xsize 205 ysize 165
                            background ("#b45309" if stable else "#4c1d95")
                            hover_background ("#d97706" if stable else "#6d28d9")
                            padding (12, 12)
                            action Function(st.click_cell, idx)
                            vbox:
                                xalign 0.5 yalign 0.5 spacing 6
                                text ("✦ D20" if stable else "◈ СБОЙ") size 30 color ("#fef08a" if stable else "#e9d5ff") xalign 0.5
                                text ("Стабилен" if stable else "Искажён") size 22 color "#f8fafc" xalign 0.5

                frame:
                    background "#0b0f1d"
                    padding (22, 14)
                    xfill True
                    text st.feedback size 24 color st.feedback_color xalign 0.5 xmaximum 1280
            else:
                null height 28
                frame:
                    background ("#143829" if st.won else "#3b1d24")
                    padding (40, 36)
                    xfill True
                    vbox:
                        spacing 18
                        xalign 0.5
                        if st.won:
                            text "Аномалия нейтрализована!" size 46 color "#86efac" xalign 0.5
                        else:
                            text "Аварийное отключение!" size 44 color "#fca5a5" xalign 0.5
                        text st.feedback size 27 color "#f1f5f9" xalign 0.5 text_align 0.5 xmaximum 1180
                        null height 10
                        hbox:
                            xalign 0.5 spacing 28
                            if not st.won:
                                textbutton "Попробовать снова":
                                    action Return("retry")
                                    background "#334155"
                                    hover_background "#475569"
                                    padding (28, 14)
                                    text_size 28
                            textbutton "Продолжить":
                                action Return("won" if st.won else "lost")
                                background "#2563eb"
                                hover_background "#3b82f6"
                                padding (40, 14)
                                text_size 30

label minigame_unknown_matrix:
    play music bgm_minigame fadeout 0.4 fadein 0.4
    label .loop:
        $ _mat_state = UnknownMatrixState()
        call screen minigame_matrix_screen(_mat_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_matrix_won = True
            $ add_mystery(1)
    play music bgm_mystery_wing fadeout 0.4 fadein 0.4
    return


# =============================================================================
# 9. «ПРОТОКОЛ 2013» (Дедуктивный шифр Mastermind у Святого тубуса)
# =============================================================================

init python:
    CIPHER_RELICS = ["Меч", "Копьё", "Гранит", "Тубус"]
    # Канонический ключ (4 слота): Тубус (2013) -> Меч -> Копьё -> Гранит
    CIPHER_SECRET = [3, 0, 1, 2]

    class TubusCipherState:
        def __init__(self):
            self.slots = [0, 1, 2, 3]
            self.history = []
            self.max_tries = 6
            self.done = False
            self.won = False
            self.feedback = "Подберите порядок 4 печатей архива 2013 года. (Подсказка: всё началось с Тубуса!)"
            self.feedback_color = "#cbd5e1"

        def cycle_slot(self, idx):
            if not self.done:
                self.slots[idx] = (self.slots[idx] + 1) % 4
                renpy.sound.play("audio/sfx/ui_click.wav")
                renpy.restart_interaction()

        def submit(self):
            if self.done:
                return
            exact = sum(1 for a, b in zip(self.slots, CIPHER_SECRET) if a == b)
            # Подсчёт совпадений без учёта позиции
            c_guess = [self.slots.count(x) for x in range(4)]
            c_sec = [CIPHER_SECRET.count(x) for x in range(4)]
            total_match = sum(min(a, b) for a, b in zip(c_guess, c_sec))
            misplaced = total_match - exact
            guess_str = " · ".join(CIPHER_RELICS[x] for x in self.slots)
            self.history.append((guess_str, exact, misplaced))
            if exact == 4:
                renpy.sound.play("audio/sfx/sfx_success.wav")
                renpy.sound.play("audio/sfx/sfx_anomaly.wav")
                self.done = True
                self.won = True
                self.feedback = "Печать 2013 года снята! Защищённый протокол Первой войны открыт."
                self.feedback_color = "#86efac"
            else:
                renpy.sound.play("audio/sfx/sfx_fail.wav")
                self.feedback = "На своих местах: {}. Есть в коде, но не там: {}.".format(exact, misplaced)
                self.feedback_color = "#fde68a"
                if len(self.history) >= self.max_tries:
                    self.done = True
                    self.won = False
                    self.feedback = "Защита архива сработала — но частичные записи всё равно пробились на экран."
                    self.feedback_color = "#fca5a5"
            renpy.restart_interaction()

screen minigame_cipher_screen(st):
    modal True
    zorder 50

    add Solid("#070a14dc")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1460 ysize 900
        background "#0f1726f5"
        padding (44, 32)

        vbox:
            spacing 18
            xfill True

            hbox:
                xfill True
                text "Протокол 2013 · Печати Святого тубуса" size 40 color "#fde68a" yalign 0.5
                hbox:
                    xalign 1.0 yalign 0.5 spacing 24
                    $ left_tr = st.max_tries - len(st.history)
                    text "Попыток: [left_tr] / [st.max_tries]" size 26 color "#93c5fd" yalign 0.5
                    textbutton "Пропустить":
                        action Return("skipped")
                        background "#29384d"
                        hover_background "#415673"
                        padding (22, 10)
                        text_size 24

            if not st.done:
                text "Кликайте по печатям, чтобы менять символы, затем нажмите «Проверить код»:" size 25 color "#cbd5e1"
                hbox:
                    xalign 0.5 spacing 26
                    for idx in range(4):
                        $ r_name = CIPHER_RELICS[st.slots[idx]]
                        button:
                            xsize 260 ysize 140
                            background "#1d2e47"
                            hover_background "#2d4870"
                            padding (16, 16)
                            action Function(st.cycle_slot, idx)
                            vbox:
                                xalign 0.5 yalign 0.5 spacing 6
                                text "Слот [idx + 1]" size 22 color "#93c5fd" xalign 0.5
                                text r_name size 34 color "#fde68a" xalign 0.5

                textbutton "Проверить код":
                    action Function(st.submit)
                    xalign 0.5
                    background "#2563eb"
                    hover_background "#3b82f6"
                    padding (52, 14)
                    text_size 30
                    text_color "#ffffff"

                frame:
                    background "#131e30"
                    padding (24, 14)
                    xfill True ysize 250
                    vbox:
                        spacing 8
                        text "История проверок:" size 23 color "#94a3b8"
                        for h_str, h_ex, h_mis in st.history[-5:]:
                            hbox:
                                xfill True
                                text h_str size 25 color "#f8fafc"
                                text "Точно: [h_ex]  ·  Не на месте: [h_mis]" size 24 color "#fde68a" xalign 1.0

                frame:
                    background "#0b101d"
                    padding (22, 12)
                    xfill True
                    text st.feedback size 24 color st.feedback_color xalign 0.5 xmaximum 1340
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
                            text "Архив 2013 года расшифрован!" size 46 color "#86efac" xalign 0.5
                        else:
                            text "Частичный доступ получен" size 44 color "#fde68a" xalign 0.5
                        text st.feedback size 27 color "#f1f5f9" xalign 0.5 text_align 0.5 xmaximum 1200
                        null height 10
                        hbox:
                            xalign 0.5 spacing 28
                            if not st.won:
                                textbutton "Попробовать снова":
                                    action Return("retry")
                                    background "#334155"
                                    hover_background "#475569"
                                    padding (28, 14)
                                    text_size 28
                            textbutton "Продолжить":
                                action Return("won" if st.won else "lost")
                                background "#2563eb"
                                hover_background "#3b82f6"
                                padding (40, 14)
                                text_size 30

label minigame_tubus_cipher:
    play music bgm_minigame fadeout 0.4 fadein 0.4
    label .loop:
        $ _ciph_state = TubusCipherState()
        call screen minigame_cipher_screen(_ciph_state)
        if _return == "retry":
            jump .loop
        if _return == "won":
            $ minigame_cipher_won = True
            $ add_mystery(1)
    play music bgm_mystery_wing fadeout 0.4 fadein 0.4
    return
