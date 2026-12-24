# СДВГ-пак аркадных мини-игр в реальном времени (№10–16):
# 10) Кофе-раш: Столовка 8:55 (Whack-a-Mole френзи 3x3 с комбо)
# 11) Удержи призыв! (Мега-кликер + прыгающие искры + CPS)
# 12) Не моргай: Когти Ассассина (Go/No-Go реакция с фейками в мс)
# 13) Турбо-Гранит: Заезд по кампусу (3-полосный Subway-раннер в реальном времени)
# 14) Снайпер-детектор: Прицелы Арчера (мульти-таргет шутер 4x3)
# 15) Хакер-спидран: Взлом серверов Арчера (скоростной ввод паттернов)
# 16) Ритм-прорыв: Барьер Лансер (4-дорожечная ритм-игра D/F/J/K)

default minigame_coffee_won = False
default minigame_summon_won = False
default minigame_assassin_won = False
default minigame_granit_won = False
default minigame_archer_won = False
default minigame_hack_won = False
default minigame_rhythm_won = False

init python:
    import random
    import time as _pytime

    # =========================================================================
    # МИНИ-ИГРА 10: КОФЕ-РАШ (СТОЛОВКА 8:55) — ФРЕНЗИ 3x3 С КОМБО
    # =========================================================================
    class CoffeeRushState(object):
        ITEMS = [
            ("coffee", "◈ КОФЕ", "+15", 15, "#f59e0b", 1.55, False),
            ("bun", "★ БУЛОЧКА", "+20", 20, "#facc15", 1.35, False),
            ("energy", "⚡ ЭНЕРГЕТИК", "+35", 35, "#22d3ee", 1.05, False),
            ("trap", "✖ ОЧЕРЕДЬ!", "-25", -25, "#ef4444", 1.40, True),
        ]

        def __init__(self):
            self.reset()

        def reset(self):
            self.score = 0
            self.goal = 150
            self.time_left = 18.0
            self.combo = 0
            self.max_combo = 0
            self.cells = [None] * 9
            self.spawn_cd = 0.0
            self.done = False
            self.won = False
            self.banner = "Хватай кофе, булочки и энергетики! Не жми красную очередь!"
            self.banner_color = "#facc15"
            self._spawn_one()
            self._spawn_one()

        def _spawn_one(self):
            empty = [i for i in range(9) if self.cells[i] is None]
            if not empty:
                return
            idx = random.choice(empty)
            r = random.random()
            if r < 0.34:
                item = self.ITEMS[0]
            elif r < 0.64:
                item = self.ITEMS[1]
            elif r < 0.80:
                item = self.ITEMS[2]
            else:
                item = self.ITEMS[3]
            self.cells[idx] = {
                "kind": item[0],
                "label": item[1],
                "sub": item[2],
                "pts": item[3],
                "color": item[4],
                "ttl": item[5],
                "trap": item[6],
            }

        def tick(self, dt=0.10):
            if self.done:
                return
            self.time_left = max(0.0, self.time_left - dt)
            for i in range(9):
                if self.cells[i] is not None:
                    self.cells[i]["ttl"] -= dt
                    if self.cells[i]["ttl"] <= 0:
                        self.cells[i] = None
            self.spawn_cd -= dt
            active = sum(1 for c in self.cells if c is not None)
            if self.spawn_cd <= 0 or active < 2:
                if active < 4:
                    self._spawn_one()
                self.spawn_cd = 0.34 if self.time_left > 8.0 else 0.24
            if self.time_left <= 0:
                self.done = True
                self.won = (self.score >= self.goal)
                renpy.sound.play("audio/sfx/sfx_success.wav" if self.won else "audio/sfx/sfx_fail.wav")

        def hit(self, idx):
            if self.done:
                return
            cell = self.cells[idx]
            if cell is None:
                return
            self.cells[idx] = None
            if cell["trap"]:
                self.combo = 0
                self.score = max(0, self.score + cell["pts"])
                self.banner = "ОЙ! Влетели в очередь деда (-25) · Комбо сброшено!"
                self.banner_color = "#f87171"
                renpy.sound.play("audio/sfx/sfx_fail.wav")
            else:
                self.combo += 1
                self.max_combo = max(self.max_combo, self.combo)
                mult = 1.0 + min(self.combo - 1, 5) * 0.25
                gain = int(round(cell["pts"] * mult))
                self.score += gain
                if self.combo >= 4:
                    self.banner = "ТУРБО-КОМБО x{}!! +{} очков! БЕЗ ТОРМОЗОВ!".format(self.combo, gain)
                    self.banner_color = "#22d3ee"
                elif self.combo >= 2:
                    self.banner = "КОМБО x{}! +{} очков!".format(self.combo, gain)
                    self.banner_color = "#4ade80"
                else:
                    self.banner = "{}! +{} очков!".format(cell["label"], gain)
                    self.banner_color = "#fde68a"
                renpy.sound.play("audio/sfx/sfx_success.wav")
                if self.score >= self.goal:
                    self.done = True
                    self.won = True
            self._spawn_one()

    # =========================================================================
    # МИНИ-ИГРА 11: УДЕРЖИ ПРИЗЫВ! — МЕГА-КЛИКЕР + ПРЫГАЮЩИЕ ИСКРЫ
    # =========================================================================
    class SummonMashState(object):
        def __init__(self):
            self.reset()

        def reset(self):
            self.charge = 24.0
            self.time_left = 12.0
            self.clicks = 0
            self.recent_clicks = []
            self.cps = 0.0
            self.spark_pos = random.randint(0, 5)
            self.spark_ttl = 1.4
            self.done = False
            self.won = False
            self.status = "ДОЛБИ ПРОБЕЛ ИЛИ КЛИКАЙ ПО КРУГУ! ЛОВИ ЗОЛОТЫЕ ИСКРЫ!"

        def _update_cps(self):
            now = _pytime.time()
            self.recent_clicks = [t for t in self.recent_clicks if now - t <= 1.0]
            self.cps = float(len(self.recent_clicks))

        def tick(self, dt=0.08):
            if self.done:
                return
            self.time_left = max(0.0, self.time_left - dt)
            drain = 0.78 if self.charge < 70 else 1.02
            self.charge = max(0.0, self.charge - drain)
            self.spark_ttl -= dt
            if self.spark_ttl <= 0:
                self.spark_pos = random.randint(0, 5)
                self.spark_ttl = 1.35
            self._update_cps()
            if self.time_left <= 0:
                self.done = True
                self.won = (self.charge >= 100.0)
                renpy.sound.play("audio/sfx/sfx_fail.wav")

        def mash(self):
            if self.done:
                return
            self.clicks += 1
            self.recent_clicks.append(_pytime.time())
            self._update_cps()
            self.charge = min(100.0, self.charge + 4.4)
            renpy.sound.play("audio/sfx/ui_click.wav")
            if self.charge >= 85:
                self.status = "ПОЧТИ 100%!! ЖМИ ДО УПОРА!!"
            elif self.charge >= 55:
                self.status = "ТУРБО-РЕЖИМ!! КРУГ РАЗГОРАЕТСЯ!!"
            else:
                self.status = "ЕЩЁ БЫСТРЕЕ!! НЕ ДАЙ ЭНЕРГИИ УПАСТЬ!"
            if self.charge >= 100.0:
                self.done = True
                self.won = True
                self.status = "ПРИЗЫВ СТАБИЛИЗИРОВАН НА 100%!"
                renpy.sound.play("audio/sfx/sfx_anomaly.wav")

        def catch_spark(self, slot):
            if self.done or slot != self.spark_pos:
                return
            self.charge = min(100.0, self.charge + 12.0)
            self.spark_pos = (slot + random.randint(1, 4)) % 6
            self.spark_ttl = 1.35
            self.status = "✦ ИСКРА ПОЙМАНА! МЕГА-БУСТ +12%!!"
            renpy.sound.play("audio/sfx/sfx_success.wav")
            if self.charge >= 100.0:
                self.done = True
                self.won = True
                self.status = "ПРИЗЫВ СТАБИЛИЗИРОВАН НА 100%!"
                renpy.sound.play("audio/sfx/sfx_anomaly.wav")

    # =========================================================================
    # МИНИ-ИГРА 12: НЕ МОРГАЙ (КОГТИ АССАССИНА) — GO / NO-GO РЕАКЦИЯ В МС
    # =========================================================================
    class AssassinReflexState(object):
        def __init__(self):
            self.reset()

        def reset(self):
            self.round_idx = 0
            self.total_rounds = 7
            self.hits = 0
            self.need_hits = 5
            self.lives = 3
            self.phase = "wait"  # wait, signal, feedback
            self.phase_timer = 0.9
            self.signal_type = "strike"  # strike, fake, crit
            self.signal_start = 0.0
            self.best_ms = None
            self.last_msg = "Приготовься! Бей на КРАСНЫЙ и ЗОЛОТОЙ, не трогай ФИОЛЕТОВЫЙ фейк!"
            self.last_color = "#cbd5e1"
            self.done = False
            self.won = False
            self.plan = ["strike", "fake", "strike", "crit", "fake", "strike", "crit"]
            random.shuffle(self.plan)

        def _next_round(self):
            if self.hits >= self.need_hits:
                self.done = True
                self.won = True
                renpy.sound.play("audio/sfx/sfx_success.wav")
                return
            if self.lives <= 0 or self.round_idx >= self.total_rounds:
                self.done = True
                self.won = (self.hits >= self.need_hits)
                renpy.sound.play("audio/sfx/sfx_success.wav" if self.won else "audio/sfx/sfx_fail.wav")
                return
            self.phase = "wait"
            self.phase_timer = random.uniform(0.65, 1.30)

        def tick(self, dt=0.05):
            if self.done:
                return
            self.phase_timer -= dt
            if self.phase == "wait" and self.phase_timer <= 0:
                self.signal_type = self.plan[self.round_idx]
                self.phase = "signal"
                self.signal_start = _pytime.time()
                if self.signal_type == "crit":
                    self.phase_timer = 1.05
                elif self.signal_type == "fake":
                    self.phase_timer = 1.00
                else:
                    self.phase_timer = 1.25
                renpy.sound.play("audio/sfx/sfx_clock_tick.wav")
            elif self.phase == "signal" and self.phase_timer <= 0:
                self.round_idx += 1
                if self.signal_type == "fake":
                    self.hits += 1
                    self.last_msg = "✓ НЕ ПОВЕЛАСЬ НА ФЕЙК! Идеальная выдержка!"
                    self.last_color = "#4ade80"
                    renpy.sound.play("audio/sfx/sfx_success.wav")
                else:
                    self.lives -= 1
                    self.last_msg = "✖ СЛИШКОМ МЕДЛЕННО! Ассассин чиркнула когтем!"
                    self.last_color = "#f87171"
                    renpy.sound.play("audio/sfx/sfx_fail.wav")
                self.phase = "feedback"
                self.phase_timer = 0.72
            elif self.phase == "feedback" and self.phase_timer <= 0:
                self._next_round()

        def press(self):
            if self.done or self.phase == "feedback":
                return
            if self.phase == "wait":
                self.lives -= 1
                self.last_msg = "✖ ФАЛЬСТАРТ! Рано дёрнулась!"
                self.last_color = "#fb923c"
                renpy.sound.play("audio/sfx/sfx_fail.wav")
                self.phase = "feedback"
                self.phase_timer = 0.70
                return
            ms = int(round((_pytime.time() - self.signal_start) * 1000.0))
            self.round_idx += 1
            if self.signal_type == "fake":
                self.lives -= 1
                self.last_msg = "✖ ПОПАЛАСЬ НА ФЕЙК! Это была обманка!"
                self.last_color = "#f87171"
                renpy.sound.play("audio/sfx/sfx_fail.wav")
            else:
                if self.best_ms is None or ms < self.best_ms:
                    self.best_ms = ms
                gain = 2 if self.signal_type == "crit" else 1
                self.hits += gain
                tag = "МОЛНИЯ!!" if ms < 380 else ("ЧЁТКО!" if ms < 650 else "УСПЕЛА!")
                bonus = " (КРИТ +2!)" if gain == 2 else ""
                self.last_msg = "⚡ {} мс — {}{}".format(ms, tag, bonus)
                self.last_color = "#facc15" if gain == 2 else "#4ade80"
                renpy.sound.play("audio/sfx/sfx_success.wav")
            self.phase = "feedback"
            self.phase_timer = 0.72

    # =========================================================================
    # МИНИ-ИГРА 13: ТУРБО-ГРАНИТ — 3-ПОЛОСНЫЙ SUBWAY-РАННЕР В РЕАЛЬНОМ ВРЕМЕНИ
    # =========================================================================
    class GranitRunnerState(object):
        def __init__(self):
            self.reset()

        def reset(self):
            self.lane = 1  # 0=лево, 1=центр, 2=право
            self.rows = [[None, None, None] for _ in range(6)]
            self.progress = 0
            self.lives = 3
            self.combo = 0
            self.step_count = 0
            self.done = False
            self.won = False
            self.banner = "A / S / D (или клик по полосе) — уворачивайся от парт, хватай ★ и ⚡!"
            self.banner_color = "#38bdf8"

        def move(self, new_lane):
            if self.done:
                return
            self.lane = max(0, min(2, new_lane))
            renpy.sound.play("audio/sfx/ui_click.wav")

        def tick(self):
            if self.done:
                return
            self.step_count += 1
            # Проверка столкновения на нижнем ярусе (row 5)
            hit_item = self.rows[5][self.lane]
            if hit_item == "obstacle":
                self.lives -= 1
                self.combo = 0
                self.banner = "БАМ!! Задели парту! (-1 ♥)"
                self.banner_color = "#f87171"
                renpy.sound.play("audio/sfx/sfx_door_thud.wav")
                if self.lives <= 0:
                    self.done = True
                    self.won = False
                    return
            elif hit_item == "star":
                self.combo += 1
                self.progress = min(100, self.progress + 8)
                self.banner = "★ ЗАЧЁТКА ПОЙМАНА! +8% · КОМБО x{}!".format(self.combo)
                self.banner_color = "#facc15"
                renpy.sound.play("audio/sfx/sfx_success.wav")
            elif hit_item == "turbo":
                self.combo += 1
                self.progress = min(100, self.progress + 14)
                self.banner = "⚡ ТУРБО-БУСТ!! +14% К ФИНИШУ!!"
                self.banner_color = "#22d3ee"
                renpy.sound.play("audio/sfx/sfx_anomaly.wav")
            else:
                self.progress = min(100, self.progress + 2)

            if self.progress >= 100:
                self.done = True
                self.won = True
                self.banner = "ФИНИШ!! ГРАНИТ НАУКИ ПРИПАРКОВАН КАК БОСС!"
                self.banner_color = "#4ade80"
                renpy.sound.play("audio/sfx/sfx_success.wav")
                return

            # Сдвиг всех рядов вниз
            new_row = [None, None, None]
            if self.step_count % 2 == 1:
                safe_lane = random.randint(0, 2)
                for l in range(3):
                    if l == safe_lane:
                        if random.random() < 0.35:
                            new_row[l] = "turbo" if random.random() < 0.28 else "star"
                    else:
                        if random.random() < 0.65:
                            new_row[l] = "obstacle"
            else:
                if random.random() < 0.55:
                    bonus_lane = random.randint(0, 2)
                    new_row[bonus_lane] = "star"
            self.rows = [new_row] + self.rows[:5]

    # =========================================================================
    # МИНИ-ИГРА 14: СНАЙПЕР-ДЕТЕКТОР (ПРИЦЕЛЫ АРЧЕРА) — ТИР 4x3
    # =========================================================================
    class ArcherDodgeState(object):
        def __init__(self):
            self.reset()

        def reset(self):
            self.cells = [None] * 12
            self.hits = 0
            self.goal = 10
            self.lives = 3
            self.combo = 0
            self.time_left = 18.0
            self.spawn_cd = 0.0
            self.done = False
            self.won = False
            self.banner = "Сбивай КРАСНЫЕ прицелы ◉ пока не дотикали! Не трогай ЗЕЛЁНЫХ студентов!"
            self.banner_color = "#facc15"
            self._spawn("target")
            self._spawn("target")

        def _spawn(self, force_kind=None):
            empty = [i for i in range(12) if self.cells[i] is None]
            if not empty:
                return
            idx = random.choice(empty)
            kind = force_kind if force_kind else ("student" if random.random() < 0.26 else "target")
            if kind == "target":
                ttl = 2.1 if self.hits < 5 else 1.75
                self.cells[idx] = {"kind": "target", "ttl": ttl, "max_ttl": ttl}
            else:
                self.cells[idx] = {"kind": "student", "ttl": 1.6, "max_ttl": 1.6}

        def tick(self, dt=0.10):
            if self.done:
                return
            self.time_left = max(0.0, self.time_left - dt)
            for i in range(12):
                c = self.cells[i]
                if c is not None:
                    c["ttl"] -= dt
                    if c["ttl"] <= 0:
                        self.cells[i] = None
                        if c["kind"] == "target":
                            self.lives -= 1
                            self.combo = 0
                            self.banner = "БАХ! Пропустила прицел Арчера! (-1 ♥)"
                            self.banner_color = "#f87171"
                            renpy.sound.play("audio/sfx/sfx_door_thud.wav")
                            if self.lives <= 0:
                                self.done = True
                                self.won = False
                                return
            self.spawn_cd -= dt
            active_targets = sum(1 for c in self.cells if c is not None and c["kind"] == "target")
            if self.spawn_cd <= 0 or active_targets == 0:
                if active_targets < 3:
                    self._spawn("target" if active_targets == 0 else None)
                self.spawn_cd = 0.72 if self.hits < 5 else 0.56
            if self.time_left <= 0:
                self.done = True
                self.won = (self.hits >= self.goal)
                renpy.sound.play("audio/sfx/sfx_success.wav" if self.won else "audio/sfx/sfx_fail.wav")

        def click_cell(self, idx):
            if self.done:
                return
            c = self.cells[idx]
            if c is None:
                return
            self.cells[idx] = None
            if c["kind"] == "student":
                self.lives -= 1
                self.combo = 0
                self.banner = "СТОЙ! Это первокурсник из массовки! (-1 ♥)"
                self.banner_color = "#fb923c"
                renpy.sound.play("audio/sfx/sfx_fail.wav")
                if self.lives <= 0:
                    self.done = True
                    self.won = False
            else:
                self.hits += 1
                self.combo += 1
                self.banner = "◉ ПРИЦЕЛ СБИТ! ({}/{}) · СЕРИЯ x{}!".format(self.hits, self.goal, self.combo)
                self.banner_color = "#4ade80" if self.combo < 3 else "#22d3ee"
                renpy.sound.play("audio/sfx/sfx_success.wav")
                if self.hits >= self.goal:
                    self.done = True
                    self.won = True
                    self.banner = "ВСЕ ПРИЦЕЛЫ СБИТЫ! АРЧЕР ОШАРАШЕН!"
                else:
                    self._spawn("target")

    # =========================================================================
    # МИНИ-ИГРА 15: ХАКЕР-СПИДРАН — СКОРОСТНОЙ ВЗЛОМ НЕОНОВЫХ УЗЛОВ
    # =========================================================================
    class YujiHackState(object):
        NODES = [
            ("01 · КЛЮЧ", "#38bdf8"),
            ("02 · ПОРТ", "#4ade80"),
            ("03 · ЯДРО", "#facc15"),
            ("04 · ЩИТ", "#c084fc"),
            ("05 · КЭШ", "#fb923c"),
            ("06 · СБРОС", "#f43f5e"),
        ]

        def __init__(self):
            self.reset()

        def reset(self):
            self.stage = 0  # 0..2 (длины 3, 4, 5)
            self.time_left = 22.0
            self.done = False
            self.won = False
            self.phase = "show"  # show, input
            self.seq = []
            self.show_idx = 0
            self.show_timer = 0.0
            self.active_flash = -1
            self.input_idx = 0
            self.banner = "ЗАПОМИНАЙ ВСПЫШКИ УЗЛОВ!"
            self.banner_color = "#38bdf8"
            self._start_stage()

        def _start_stage(self):
            length = 3 + self.stage
            self.seq = [random.randint(0, 5) for _ in range(length)]
            self.phase = "show"
            self.show_idx = 0
            self.active_flash = self.seq[0]
            self.show_timer = 0.52
            self.input_idx = 0
            self.banner = "ФАЗА {}/3: ЗАПОМИНАЙ ПОСЛЕДОВАТЕЛЬНОСТЬ ({} узлов)!".format(self.stage + 1, length)
            self.banner_color = "#38bdf8"
            renpy.sound.play("audio/sfx/sfx_clock_tick.wav")

        def tick(self, dt=0.08):
            if self.done:
                return
            if self.phase == "input":
                self.time_left = max(0.0, self.time_left - dt)
                if self.time_left <= 0:
                    self.done = True
                    self.won = False
                    self.banner = "ФАЕРВОЛ АРЧЕРА ПЕРЕХВАТИЛ СОЕДИНЕНИЕ!"
                    self.banner_color = "#f87171"
                    renpy.sound.play("audio/sfx/sfx_fail.wav")
                    return
            elif self.phase == "show":
                self.show_timer -= dt
                if self.show_timer <= 0:
                    if self.active_flash != -1:
                        self.active_flash = -1
                        self.show_timer = 0.14
                    else:
                        self.show_idx += 1
                        if self.show_idx >= len(self.seq):
                            self.phase = "input"
                            self.banner = "ВВОДИ КОД СЕЙЧАС! (КЛИК ИЛИ ЦИФРЫ 1–6)"
                            self.banner_color = "#facc15"
                        else:
                            self.active_flash = self.seq[self.show_idx]
                            self.show_timer = 0.48
                            renpy.sound.play("audio/sfx/sfx_clock_tick.wav")

        def press(self, node_idx):
            if self.done or self.phase != "input":
                return
            if node_idx == self.seq[self.input_idx]:
                self.input_idx += 1
                renpy.sound.play("audio/sfx/sfx_success.wav")
                if self.input_idx >= len(self.seq):
                    self.stage += 1
                    if self.stage >= 3:
                        self.done = True
                        self.won = True
                        self.banner = "ВЗЛОМ ЗАВЕРШЁН НА 100%! КАНАЛ АРЧЕРА СБИТ!"
                        self.banner_color = "#4ade80"
                        renpy.sound.play("audio/sfx/sfx_anomaly.wav")
                    else:
                        self._start_stage()
                else:
                    self.banner = "ЧЁТКО! УЗЕЛ {}/{} ПРОЙДЕН!".format(self.input_idx, len(self.seq))
                    self.banner_color = "#4ade80"
            else:
                self.input_idx = 0
                self.time_left = max(0.0, self.time_left - 2.0)
                self.banner = "СБОЙ ПАКЕТА (-2с)! Повтори фазу с первого узла!"
                self.banner_color = "#f87171"
                renpy.sound.play("audio/sfx/sfx_fail.wav")

    # =========================================================================
    # МИНИ-ИГРА 16: РИТМ-ПРОРЫВ (БАРЬЕР ЛАНСЕР) — 4-ДОРОЖЕЧНАЯ РИТМ-ИГРА
    # =========================================================================
    class BarrierRhythmState(object):
        LANES = [
            ("D", "#38bdf8"),
            ("F", "#c084fc"),
            ("J", "#f43f5e"),
            ("K", "#facc15"),
        ]

        def __init__(self):
            self.reset()

        def reset(self):
            self.notes = []  # список словарей {lane, y} где y от 0.0 до 1.0
            self.hits = 0
            self.goal = 12
            self.misses = 0
            self.max_misses = 6
            self.combo = 0
            self.spawn_cd = 0.15
            self.flash_lane = -1
            self.flash_ttl = 0.0
            self.done = False
            self.won = False
            self.banner = "Жми D / F / J / K (или кликай по дорожке), когда нота в ЗОНЕ УДАРА!"
            self.banner_color = "#38bdf8"

        def tick(self, dt=0.07):
            if self.done:
                return
            if self.flash_ttl > 0:
                self.flash_ttl -= dt
                if self.flash_ttl <= 0:
                    self.flash_lane = -1
            speed = 0.56 if self.hits < 6 else 0.68
            alive = []
            for n in self.notes:
                n["y"] += speed * dt
                if n["y"] > 1.04:
                    self.misses += 1
                    self.combo = 0
                    self.banner = "ПРОПУСК! Барьер сжимается! (Промахи: {}/{})".format(self.misses, self.max_misses)
                    self.banner_color = "#f87171"
                    renpy.sound.play("audio/sfx/sfx_fail.wav")
                    if self.misses >= self.max_misses:
                        self.done = True
                        self.won = False
                        return
                else:
                    alive.append(n)
            self.notes = alive

            self.spawn_cd -= dt
            if self.spawn_cd <= 0:
                lane = random.randint(0, 3)
                self.notes.append({"lane": lane, "y": 0.0})
                self.spawn_cd = 0.62 if self.hits < 6 else 0.48

        def hit_lane(self, lane):
            if self.done:
                return
            self.flash_lane = lane
            self.flash_ttl = 0.14
            best_i = -1
            best_dist = 99.0
            for i, n in enumerate(self.notes):
                if n["lane"] == lane and 0.64 <= n["y"] <= 1.02:
                    d = abs(n["y"] - 0.84)
                    if d < best_dist:
                        best_dist = d
                        best_i = i
            if best_i >= 0:
                self.notes.pop(best_i)
                self.hits += 1
                self.combo += 1
                rating = "★ PERFECT!!" if best_dist <= 0.09 else "✓ GOOD!"
                self.banner = "{} Прорыв {}/{} · КОМБО x{}!".format(rating, self.hits, self.goal, self.combo)
                self.banner_color = "#facc15" if best_dist <= 0.09 else "#4ade80"
                renpy.sound.play("audio/sfx/sfx_success.wav")
                if self.hits >= self.goal:
                    self.done = True
                    self.won = True
                    self.banner = "БАРЬЕР ЛАНСЕР РАЗБИТ ВДРЕБЕЗГИ!!"
                    renpy.sound.play("audio/sfx/sfx_anomaly.wav")
            else:
                self.combo = 0
                self.banner = "МИМО ТАКТА! Лови ноту внутри белой линии!"
                self.banner_color = "#fb923c"
                renpy.sound.play("audio/sfx/ui_click.wav")


# =============================================================================
# ЭКРАН 10: КОФЕ-РАШ (СТОЛОВКА 8:55)
# =============================================================================
screen minigame_coffee_screen(st):
    modal True
    zorder 60
    add Solid("#070d17e6")

    if not st.done:
        timer 0.10 repeat True action Function(st.tick, 0.10)

    $ coffee_t = "{:.1f}".format(st.time_left)
    frame:
        xalign 0.5 yalign 0.5
        xsize 1380 ysize 860
        background "#0e1726fa"
        padding (42, 30)

        vbox:
            spacing 16
            xfill True
            hbox:
                xfill True
                text "КОФЕ-РАШ: СТОЛОВКА 8:55" size 42 color "#facc15"
                text "Очки: [st.score] / [st.goal]  ·  Время: [coffee_t]с" size 30 color ("#4ade80" if st.time_left > 5.0 else "#f87171") xalign 1.0 yalign 0.5

            hbox:
                xfill True
                text st.banner size 25 color st.banner_color
                if st.combo >= 2:
                    text "⚡ КОМБО x[st.combo]!" size 28 color "#22d3ee" xalign 1.0

            bar:
                value StaticValue(min(st.score, st.goal), st.goal)
                xsize 1296 ysize 18
                left_bar Solid("#facc15")
                right_bar Solid("#1b2940")

            if not st.done:
                grid 3 3:
                    spacing 18
                    xalign 0.5
                    for idx in range(9):
                        $ cell = st.cells[idx]
                        if cell is not None:
                            button:
                                xsize 400 ysize 155
                                background (cell["color"] if not cell["trap"] else "#7f1d1d")
                                hover_background ("#ffffff" if not cell["trap"] else "#991b1b")
                                padding (16, 14)
                                action Function(st.hit, idx)
                                vbox:
                                    xalign 0.5 yalign 0.5 spacing 6
                                    text cell["label"] size 34 color ("#0b1120" if not cell["trap"] else "#fecaca") xalign 0.5
                                    text cell["sub"] size 26 color ("#0f172a" if not cell["trap"] else "#fca5a5") xalign 0.5
                        else:
                            frame:
                                xsize 400 ysize 155
                                background "#142033"
                                text "·" size 32 color "#334155" xalign 0.5 yalign 0.5

                hbox:
                    spacing 18 xalign 1.0
                    textbutton "Пропустить" action Return(False) background "#242c38" hover_background "#394557" padding (24, 10) text_size 23 text_color "#cbd5e1"
            else:
                frame:
                    background ("#143326" if st.won else "#361820")
                    padding (36, 32)
                    xfill True
                    vbox:
                        spacing 14
                        text ("УСПЕЛИ ДО ЗВОНКА! (+1 ♥ Друг детства)" if st.won else "Очередь победила... но кофе мы всё равно взяли!") size 36 color ("#86efac" if st.won else "#fca5a5")
                        text "Итоговый счёт: [st.score] очков · Максимальное комбо: x[st.max_combo]" size 26 color "#e2e8f0"
                        hbox:
                            spacing 18
                            if not st.won:
                                textbutton "Ещё разок!" action Function(st.reset) background "#2563eb" hover_background "#3b82f6" padding (28, 12) text_size 26 text_color "#ffffff"
                            textbutton "Продолжить" action Return(st.won) background "#16a34a" hover_background "#22c55e" padding (32, 12) text_size 26 text_color "#ffffff"

label minigame_coffee_rush:
    $ _st_coffee = CoffeeRushState()
    play music bgm_minigame fadeout 0.4 fadein 0.4
    call screen minigame_coffee_screen(_st_coffee)
    $ minigame_coffee_won = bool(_return)
    if minigame_coffee_won:
        $ add_affinity("friend", 1)
    return


# =============================================================================
# ЭКРАН 11: УДЕРЖИ ПРИЗЫВ! — МЕГА-КЛИКЕР + ИСКРЫ
# =============================================================================
screen minigame_summon_screen(st):
    modal True
    zorder 60
    add Solid("#070c18eb")

    if not st.done:
        timer 0.08 repeat True action Function(st.tick, 0.08)
        key "K_SPACE" action Function(st.mash)
        key "K_RETURN" action Function(st.mash)

    $ bar_col = "#38bdf8" if st.charge < 45 else ("#22d3ee" if st.charge < 75 else "#facc15")
    $ sum_t = "{:.1f}".format(st.time_left)
    $ sum_cps = "{:.0f}".format(st.cps)
    $ sum_pct = "{:.0f}".format(st.charge)

    frame:
        xalign 0.5 yalign 0.5
        xsize 1380 ysize 860
        background "#0d1526fa"
        padding (42, 30)

        vbox:
            spacing 16
            xfill True
            hbox:
                xfill True
                text "УДЕРЖИ ПРИЗЫВ СЕЙБЕРА!" size 42 color bar_col
                text "Время: [sum_t]с  ·  Темп: [sum_cps] кл/с" size 28 color ("#facc15" if st.cps >= 5 else "#cbd5e1") xalign 1.0 yalign 0.5

            text st.status size 26 color "#fde68a"

            hbox:
                xfill True
                text "СТАБИЛИЗАЦИЯ КРУГА" size 24 color "#94a3b8"
                text "[sum_pct]%" size 32 color bar_col xalign 1.0

            bar:
                value StaticValue(int(st.charge), 100)
                xsize 1296 ysize 28
                left_bar Solid(bar_col)
                right_bar Solid("#172338")

            if not st.done:
                # Верхний ряд прыгающих искр (слоты 0, 1, 2)
                hbox:
                    spacing 22 xalign 0.5
                    for s in range(3):
                        if st.spark_pos == s:
                            textbutton "✦ ИСКРА +12% ✦" action Function(st.catch_spark, s) xsize 390 ysize 100 background "#ca8a04" hover_background "#facc15" text_size 28 text_color "#0f172a" text_xalign 0.5
                        else:
                            frame:
                                xsize 390 ysize 100
                                background "#121d30"
                                text "·" size 28 color "#334155" xalign 0.5 yalign 0.5

                # Гигантская центральная кнопка кликера
                button:
                    xalign 0.5
                    xsize 860 ysize 190
                    background ("#1d4ed8" if st.charge < 75 else "#b45309")
                    hover_background ("#2563eb" if st.charge < 75 else "#d97706")
                    action Function(st.mash)
                    vbox:
                        xalign 0.5 yalign 0.5 spacing 8
                        text "⚡ СТАБИЛИЗИРОВАТЬ! ⚡" size 44 color "#ffffff" xalign 0.5
                        text "Долби ПРОБЕЛ или кликай сюда как бешеный! (Кликов: [st.clicks])" size 23 color "#fde68a" xalign 0.5

                # Нижний ряд прыгающих искр (слоты 3, 4, 5)
                hbox:
                    spacing 22 xalign 0.5
                    for s in range(3, 6):
                        if st.spark_pos == s:
                            textbutton "✦ ИСКРА +12% ✦" action Function(st.catch_spark, s) xsize 390 ysize 100 background "#ca8a04" hover_background "#facc15" text_size 28 text_color "#0f172a" text_xalign 0.5
                        else:
                            frame:
                                xsize 390 ysize 100
                                background "#121d30"
                                text "·" size 28 color "#334155" xalign 0.5 yalign 0.5

                hbox:
                    xalign 1.0
                    textbutton "Пропустить" action Return(False) background "#242c38" hover_background "#394557" padding (24, 10) text_size 23 text_color "#cbd5e1"
            else:
                frame:
                    background ("#143326" if st.won else "#361820")
                    padding (36, 34)
                    xfill True
                    vbox:
                        spacing 14
                        text ("КРУГ СТАБИЛИЗИРОВАН! (+1 ♥ Анимечник · +1 ✦ Мистика)" if st.won else "Круг рванул со вспышкой — но Сейбер всё равно явился!") size 34 color ("#86efac" if st.won else "#fca5a5")
                        text "Всего нажатий: [st.clicks] · Финальный заряд: [sum_pct]%" size 25 color "#e2e8f0"
                        hbox:
                            spacing 18
                            if not st.won:
                                textbutton "Повторить" action Function(st.reset) background "#2563eb" hover_background "#3b82f6" padding (28, 12) text_size 26 text_color "#ffffff"
                            textbutton "Продолжить" action Return(st.won) background "#16a34a" hover_background "#22c55e" padding (32, 12) text_size 26 text_color "#ffffff"

label minigame_summon_mash:
    $ _st_summon = SummonMashState()
    play music bgm_battle fadeout 0.3 fadein 0.3
    call screen minigame_summon_screen(_st_summon)
    $ minigame_summon_won = bool(_return)
    if minigame_summon_won:
        $ add_affinity("animechnik", 1)
        $ add_mystery(1)
    return


# =============================================================================
# ЭКРАН 12: НЕ МОРГАЙ — РЕАКЦИЯ ПРОТИВ КОГТЕЙ АССАССИНА
# =============================================================================
screen minigame_assassin_screen(st):
    modal True
    zorder 60
    add Solid("#070c16eb")

    if not st.done:
        timer 0.05 repeat True action Function(st.tick, 0.05)
        key "K_SPACE" action Function(st.press)

    frame:
        xalign 0.5 yalign 0.5
        xsize 1380 ysize 840
        background "#0f1729fa"
        padding (44, 32)

        vbox:
            spacing 18
            xfill True
            hbox:
                xfill True
                text "НЕ МОРГАЙ: КОГТИ АССАССИНА" size 42 color "#c084fc"
                $ hearts = "♥ " * max(0, st.lives)
                text "Успехи: [st.hits]/[st.need_hits]  ·  Раунд: [st.round_idx]/[st.total_rounds]  ·  [hearts]" size 28 color "#f87171" xalign 1.0 yalign 0.5

            text st.last_msg size 27 color st.last_color

            if not st.done:
                if st.phase == "wait":
                    button:
                        xalign 0.5 xsize 1240 ysize 430
                        background "#172236"
                        hover_background "#1d2b44"
                        action Function(st.press)
                        vbox:
                            xalign 0.5 yalign 0.5 spacing 12
                            text "...СМОТРИ НА ТЕНИ..." size 52 color "#94a3b8" xalign 0.5
                            text "Не нажимай раньше сигнала!" size 26 color "#64748b" xalign 0.5
                elif st.phase == "signal":
                    $ bg_sig = "#dc2626" if st.signal_type == "strike" else ("#7e22ce" if st.signal_type == "fake" else "#ca8a04")
                    $ sig_title = "⚡ УДАР! ЖМИ СЕЙЧАС! ⚡" if st.signal_type == "strike" else ("✖ ФЕЙК! НЕ ТРОГАЙ! ✖" if st.signal_type == "fake" else "★ КОНТРУДАР x2! ЖМИ!! ★")
                    $ sig_sub = "ПРОБЕЛ или КЛИК по экрану!" if st.signal_type != "fake" else "Убери палец — это обманка Ассассина!"
                    button:
                        xalign 0.5 xsize 1240 ysize 430
                        background bg_sig
                        hover_background bg_sig
                        action Function(st.press)
                        vbox:
                            xalign 0.5 yalign 0.5 spacing 14
                            text sig_title size 58 color "#ffffff" xalign 0.5
                            text sig_sub size 30 color "#fef08a" xalign 0.5
                else:
                    frame:
                        xalign 0.5 xsize 1240 ysize 430
                        background "#131e30"
                        vbox:
                            xalign 0.5 yalign 0.5 spacing 12
                            text st.last_msg size 40 color st.last_color xalign 0.5 text_align 0.5 xmaximum 1140
                            if st.best_ms is not None:
                                text "Лучшая реакция: [st.best_ms] мс" size 26 color "#93c5fd" xalign 0.5

                hbox:
                    xfill True
                    text "Красный / Золотой = жми ПРОБЕЛ или клик · Фиолетовый = НЕ жми" size 22 color "#94a3b8" yalign 0.5
                    textbutton "Пропустить" action Return(False) background "#242c38" hover_background "#394557" padding (24, 10) text_size 23 text_color "#cbd5e1"
            else:
                frame:
                    background ("#143326" if st.won else "#361820")
                    padding (36, 34)
                    xfill True
                    vbox:
                        spacing 14
                        text ("АССАССИН В ВОСТОРГЕ ОТ ТВОЕЙ РЕАКЦИИ! (+1 ♥ Юдзи)" if st.won else "Ассассин оказалась быстрее — но драку остановили вовремя.") size 34 color ("#86efac" if st.won else "#fca5a5")
                        if st.best_ms is not None:
                            text "Лучший рефлекс: [st.best_ms] мс · Засчитано: [st.hits] из [st.need_hits]" size 26 color "#e2e8f0"
                        hbox:
                            spacing 18
                            if not st.won:
                                textbutton "Реванш" action Function(st.reset) background "#2563eb" hover_background "#3b82f6" padding (28, 12) text_size 26 text_color "#ffffff"
                            textbutton "Продолжить" action Return(st.won) background "#16a34a" hover_background "#22c55e" padding (32, 12) text_size 26 text_color "#ffffff"

label minigame_assassin_reflex:
    $ _st_ass = AssassinReflexState()
    play music bgm_battle fadeout 0.3 fadein 0.3
    call screen minigame_assassin_screen(_st_ass)
    $ minigame_assassin_won = bool(_return)
    if minigame_assassin_won:
        $ add_affinity("yuji", 1)
    return


# =============================================================================
# ЭКРАН 13: ТУРБО-ГРАНИТ — 3-ПОЛОСНЫЙ SUBWAY-РАННЕР
# =============================================================================
screen minigame_granit_screen(st):
    modal True
    zorder 60
    add Solid("#070c17ea")

    if not st.done:
        $ tick_speed = 0.25 if st.progress < 50 else 0.19
        timer tick_speed repeat True action Function(st.tick)
        key "K_a" action Function(st.move, 0)
        key "K_LEFT" action Function(st.move, max(0, st.lane - 1))
        key "K_s" action Function(st.move, 1)
        key "K_DOWN" action Function(st.move, 1)
        key "K_d" action Function(st.move, 2)
        key "K_RIGHT" action Function(st.move, min(2, st.lane + 1))

    frame:
        xalign 0.5 yalign 0.5
        xsize 1380 ysize 890
        background "#0e1726fa"
        padding (40, 26)

        vbox:
            spacing 12
            xfill True
            hbox:
                xfill True
                text "ТУРБО-ГРАНИТ: ЗАЕЗД ПО КАМПУСУ" size 40 color "#38bdf8"
                $ hearts = "♥ " * max(0, st.lives)
                text "Дистанция: [st.progress]%  ·  [hearts]" size 30 color "#facc15" xalign 1.0 yalign 0.5

            text st.banner size 24 color st.banner_color

            bar:
                value StaticValue(st.progress, 100)
                xsize 1300 ysize 16
                left_bar Solid("#38bdf8")
                right_bar Solid("#172338")

            if not st.done:
                # 6 ярусов x 3 полосы — клик по любой клетке переводит на эту полосу!
                vbox:
                    spacing 8
                    xalign 0.5
                    for r in range(6):
                        hbox:
                            spacing 16
                            for l in range(3):
                                $ obj = st.rows[r][l]
                                $ is_player = (r == 5 and l == st.lane)
                                button:
                                    xsize 410 ysize 88
                                    action Function(st.move, l)
                                    if is_player:
                                        background "#1d4ed8"
                                        hover_background "#2563eb"
                                    elif obj == "obstacle":
                                        background "#991b1b"
                                        hover_background "#b91c1c"
                                    elif obj == "star":
                                        background "#a16207"
                                        hover_background "#ca8a04"
                                    elif obj == "turbo":
                                        background "#0e7490"
                                        hover_background "#0891b2"
                                    else:
                                        background "#142033"
                                        hover_background "#1d2e47"

                                    if is_player:
                                        text "▲ ГРАНИТ (ТЫ) ▲" size 28 color "#ffffff" xalign 0.5 yalign 0.5
                                    elif obj == "obstacle":
                                        text "✖ ПАРТА!" size 28 color "#fecaca" xalign 0.5 yalign 0.5
                                    elif obj == "star":
                                        text "★ ЗАЧЁТКА +8%" size 26 color "#fef08a" xalign 0.5 yalign 0.5
                                    elif obj == "turbo":
                                        text "⚡ ТУРБО +14%" size 26 color "#a5f3fc" xalign 0.5 yalign 0.5
                                    else:
                                        text "·" size 24 color "#334155" xalign 0.5 yalign 0.5

                hbox:
                    xfill True
                    text "Управление: A / S / D, стрелки или клик прямо по полосе" size 22 color "#94a3b8" yalign 0.5
                    textbutton "Пропустить" action Return(False) background "#242c38" hover_background "#394557" padding (24, 10) text_size 23 text_color "#cbd5e1"
            else:
                frame:
                    background ("#143326" if st.won else "#361820")
                    padding (36, 32)
                    xfill True
                    vbox:
                        spacing 14
                        text ("ДРИФТ НА ГРАНИТЕ УДАЛСЯ! (+1 ♥ Дарья)" if st.won else "Влетели в парты — Райдер экстренно затормозил!") size 34 color ("#86efac" if st.won else "#fca5a5")
                        text "Пройдено: [st.progress]% · Лучшая серия бонусов: x[st.combo]" size 26 color "#e2e8f0"
                        hbox:
                            spacing 18
                            if not st.won:
                                textbutton "Ещё заезд!" action Function(st.reset) background "#2563eb" hover_background "#3b82f6" padding (28, 12) text_size 26 text_color "#ffffff"
                            textbutton "Продолжить" action Return(st.won) background "#16a34a" hover_background "#22c55e" padding (32, 12) text_size 26 text_color "#ffffff"

label minigame_granit_runner:
    $ _st_granit = GranitRunnerState()
    play music bgm_minigame fadeout 0.3 fadein 0.3
    call screen minigame_granit_screen(_st_granit)
    $ minigame_granit_won = bool(_return)
    if minigame_granit_won:
        $ add_affinity("darya", 1)
    return


# =============================================================================
# ЭКРАН 14: СНАЙПЕР-ДЕТЕКТОР (ПРИЦЕЛЫ АРЧЕРА) — ТИР 4x3
# =============================================================================
screen minigame_archer_screen(st):
    modal True
    zorder 60
    add Solid("#070c17ea")

    if not st.done:
        timer 0.10 repeat True action Function(st.tick, 0.10)

    $ arch_t = "{:.1f}".format(st.time_left)
    frame:
        xalign 0.5 yalign 0.5
        xsize 1400 ysize 860
        background "#0e1726fa"
        padding (40, 28)

        vbox:
            spacing 16
            xfill True
            hbox:
                xfill True
                text "СНАЙПЕР-ДЕТЕКТОР: ПРИЦЕЛЫ АРЧЕРА" size 40 color "#f43f5e"
                $ hearts = "♥ " * max(0, st.lives)
                text "Сбито: [st.hits]/[st.goal]  ·  Время: [arch_t]с  ·  [hearts]" size 28 color "#facc15" xalign 1.0 yalign 0.5

            text st.banner size 25 color st.banner_color

            bar:
                value StaticValue(st.hits, st.goal)
                xsize 1320 ysize 16
                left_bar Solid("#f43f5e")
                right_bar Solid("#172338")

            if not st.done:
                grid 4 3:
                    spacing 16
                    xalign 0.5
                    for idx in range(12):
                        $ c = st.cells[idx]
                        if c is not None and c["kind"] == "target":
                            $ c_ttl_str = "{:.1f}с".format(max(0.0, c["ttl"]))
                            button:
                                xsize 310 ysize 160
                                background ("#be123c" if c["ttl"] > 0.7 else "#ef4444")
                                hover_background "#fb7185"
                                action Function(st.click_cell, idx)
                                vbox:
                                    xalign 0.5 yalign 0.5 spacing 8
                                    text "◉ ПРИЦЕЛ!" size 32 color "#ffffff" xalign 0.5
                                    text c_ttl_str size 26 color "#fef08a" xalign 0.5
                        elif c is not None and c["kind"] == "student":
                            button:
                                xsize 310 ysize 160
                                background "#166534"
                                hover_background "#15803d"
                                action Function(st.click_cell, idx)
                                vbox:
                                    xalign 0.5 yalign 0.5 spacing 8
                                    text "♦ СТУДЕНТ" size 28 color "#bbf7d0" xalign 0.5
                                    text "НЕ СТРЕЛЯТЬ!" size 20 color "#86efac" xalign 0.5
                        else:
                            frame:
                                xsize 310 ysize 160
                                background "#142033"
                                text "·" size 28 color "#334155" xalign 0.5 yalign 0.5

                hbox:
                    xalign 1.0
                    textbutton "Пропустить" action Return(False) background "#242c38" hover_background "#394557" padding (24, 10) text_size 23 text_color "#cbd5e1"
            else:
                frame:
                    background ("#143326" if st.won else "#361820")
                    padding (36, 32)
                    xfill True
                    vbox:
                        spacing 14
                        text ("ВСЕ ПРИЦЕЛЫ СБИТЫ! ПЕРВОКУРСНИКИ СПАСЕНЫ! (+1 ✦ Мистика)" if st.won else "Арчер успел напугать коридор, но преподавательница остановила его!") size 32 color ("#86efac" if st.won else "#fca5a5")
                        text "Сбито целей: [st.hits] из [st.goal]" size 26 color "#e2e8f0"
                        hbox:
                            spacing 18
                            if not st.won:
                                textbutton "Повторить" action Function(st.reset) background "#2563eb" hover_background "#3b82f6" padding (28, 12) text_size 26 text_color "#ffffff"
                            textbutton "Продолжить" action Return(st.won) background "#16a34a" hover_background "#22c55e" padding (32, 12) text_size 26 text_color "#ffffff"

label minigame_archer_dodge:
    $ _st_archer = ArcherDodgeState()
    play music bgm_battle fadeout 0.3 fadein 0.3
    call screen minigame_archer_screen(_st_archer)
    $ minigame_archer_won = bool(_return)
    if minigame_archer_won:
        $ add_mystery(1)
    return


# =============================================================================
# ЭКРАН 15: ХАКЕР-СПИДРАН (РУТ ЮДЗИ)
# =============================================================================
screen minigame_hack_screen(st):
    modal True
    zorder 60
    add Solid("#060b14ee")

    if not st.done:
        timer 0.08 repeat True action Function(st.tick, 0.08)
        key "K_1" action Function(st.press, 0)
        key "K_2" action Function(st.press, 1)
        key "K_3" action Function(st.press, 2)
        key "K_4" action Function(st.press, 3)
        key "K_5" action Function(st.press, 4)
        key "K_6" action Function(st.press, 5)

    $ cur_stage = min(st.stage + 1, 3)
    $ hack_t = "{:.1f}".format(st.time_left)
    frame:
        xalign 0.5 yalign 0.5
        xsize 1380 ysize 840
        background "#0b1424fa"
        padding (44, 30)

        vbox:
            spacing 18
            xfill True
            hbox:
                xfill True
                text "ХАКЕР-СПИДРАН: ВЗЛОМ КАНАЛА АРЧЕРА" size 40 color "#22d3ee"
                text "Фаза: [cur_stage]/3  ·  Таймер: [hack_t]с" size 29 color ("#4ade80" if st.time_left > 6.0 else "#f87171") xalign 1.0 yalign 0.5

            text st.banner size 26 color st.banner_color

            bar:
                value StaticValue(st.stage * 10 + st.input_idx, 30)
                xsize 1292 ysize 16
                left_bar Solid("#22d3ee")
                right_bar Solid("#172338")

            if not st.done:
                grid 3 2:
                    spacing 20
                    xalign 0.5
                    for i, (nlabel, ncol) in enumerate(st.NODES):
                        $ is_lit = (st.active_flash == i)
                        button:
                            xsize 400 ysize 210
                            background (ncol if is_lit else "#152236")
                            hover_background ("#233857" if st.phase == "input" else "#152236")
                            action Function(st.press, i)
                            vbox:
                                xalign 0.5 yalign 0.5 spacing 10
                                text ("★ " + nlabel + " ★" if is_lit else nlabel) size 34 color ("#090d16" if is_lit else ncol) xalign 0.5
                                text ("ГОРИТ!" if is_lit else ("Клавиша " + str(i + 1))) size 22 color ("#0f172a" if is_lit else "#94a3b8") xalign 0.5

                hbox:
                    xfill True
                    text ("Смотри внимательно..." if st.phase == "show" else "Жми узлы в том же порядке (клик или клавиши 1–6)") size 23 color "#94a3b8" yalign 0.5
                    textbutton "Пропустить" action Return(False) background "#242c38" hover_background "#394557" padding (24, 10) text_size 23 text_color "#cbd5e1"
            else:
                frame:
                    background ("#143326" if st.won else "#361820")
                    padding (36, 32)
                    xfill True
                    vbox:
                        spacing 14
                        text ("СЕРВЕР ВЗЛОМАН! ЮДЗИ ПРИКРЫЛ ПЕРИМЕТР! (+2 ♥ Юдзи)" if st.won else "Сигнал оборвался — придётся идти в лоб!") size 34 color ("#86efac" if st.won else "#fca5a5")
                        hbox:
                            spacing 18
                            if not st.won:
                                textbutton "Повторить взлом" action Function(st.reset) background "#2563eb" hover_background "#3b82f6" padding (28, 12) text_size 26 text_color "#ffffff"
                            textbutton "Продолжить" action Return(st.won) background "#16a34a" hover_background "#22c55e" padding (32, 12) text_size 26 text_color "#ffffff"

label minigame_yuji_hack:
    $ _st_hack = YujiHackState()
    play music bgm_minigame fadeout 0.3 fadein 0.3
    call screen minigame_hack_screen(_st_hack)
    $ minigame_hack_won = bool(_return)
    if minigame_hack_won:
        $ add_affinity("yuji", 2)
    return


# =============================================================================
# ЭКРАН 16: РИТМ-ПРОРЫВ БАРЬЕРА ЛАНСЕР (РУТ ДРУГА ДЕТСТВА) — 4 ДОРОЖКИ
# =============================================================================
screen minigame_rhythm_screen(st):
    modal True
    zorder 60
    add Solid("#070c18ee")

    if not st.done:
        timer 0.07 repeat True action Function(st.tick, 0.07)
        key "K_d" action Function(st.hit_lane, 0)
        key "K_f" action Function(st.hit_lane, 1)
        key "K_j" action Function(st.hit_lane, 2)
        key "K_k" action Function(st.hit_lane, 3)

    frame:
        xalign 0.5 yalign 0.5
        xsize 1380 ysize 880
        background "#0e1726fa"
        padding (42, 26)

        vbox:
            spacing 14
            xfill True
            hbox:
                xfill True
                text "РИТМ-ПРОРЫВ: БАРЬЕР ЛАНСЕР" size 40 color "#c084fc"
                text "Прорыв: [st.hits]/[st.goal]  ·  Промахи: [st.misses]/[st.max_misses]" size 28 color ("#4ade80" if st.misses < 4 else "#f87171") xalign 1.0 yalign 0.5

            text st.banner size 25 color st.banner_color

            bar:
                value StaticValue(st.hits, st.goal)
                xsize 1296 ysize 16
                left_bar Solid("#c084fc")
                right_bar Solid("#172338")

            if not st.done:
                # Игровое поле 4 дорожек высотой 540px
                fixed:
                    xalign 0.5
                    xsize 1040 ysize 550

                    # 4 дорожки-фона
                    hbox:
                        spacing 24
                        for l, (kname, lcol) in enumerate(st.LANES):
                            frame:
                                xsize 242 ysize 550
                                background ("#1e2f4a" if st.flash_lane == l else "#131e30")
                                padding (0, 0)
                                add Solid(lcol + "28") xsize 242 ysize 4 ypos 0

                    # Белая линия зоны удара (центр на y = 0.84 -> 382 + 22 = 404px)
                    add Solid("#ffffff38") xsize 1040 ysize 76 ypos 366
                    add Solid("#facc15aa") xsize 1040 ysize 4 ypos 402

                    # Падающие ноты
                    for n in st.notes:
                        $ l = n["lane"]
                        $ lcol = st.LANES[l][1]
                        $ nx = l * 266 + 21
                        $ ny = int(n["y"] * 455)
                        frame:
                            xpos nx ypos ny
                            xsize 200 ysize 44
                            background lcol
                            padding (0, 0)
                            text "★" size 28 color "#0b1120" xalign 0.5 yalign 0.5

                    # Кнопки удара внизу каждой дорожки
                    hbox:
                        ypos 470 spacing 24
                        for l, (kname, lcol) in enumerate(st.LANES):
                            textbutton ("УДАР (" + kname + ")"):
                                action Function(st.hit_lane, l)
                                xsize 242 ysize 76
                                background (lcol if st.flash_lane == l else "#1c2d45")
                                hover_background lcol
                                text_size 28
                                text_color ("#0b1120" if st.flash_lane == l else "#ffffff")
                                text_hover_color "#0b1120"
                                text_xalign 0.5

                hbox:
                    xfill True
                    text "Клавиши D / F / J / K или клик по кнопкам под дорожками, когда нота ★ на жёлтой линии!" size 22 color "#94a3b8" yalign 0.5
                    textbutton "Пропустить" action Return(False) background "#242c38" hover_background "#394557" padding (24, 10) text_size 23 text_color "#cbd5e1"
            else:
                frame:
                    background ("#143326" if st.won else "#361820")
                    padding (36, 32)
                    xfill True
                    vbox:
                        spacing 14
                        text ("БАРЬЕР ЛАНСЕР РАЗБИТ В РИТМЕ! (+2 ♥ Друг детства)" if st.won else "Барьер дрогнул от ваших слов — но пробить ритм полностью не вышло.") size 32 color ("#86efac" if st.won else "#fca5a5")
                        text "Попаданий: [st.hits] из [st.goal] · Промахов: [st.misses]" size 26 color "#e2e8f0"
                        hbox:
                            spacing 18
                            if not st.won:
                                textbutton "Ещё попытка" action Function(st.reset) background "#2563eb" hover_background "#3b82f6" padding (28, 12) text_size 26 text_color "#ffffff"
                            textbutton "Продолжить" action Return(st.won) background "#16a34a" hover_background "#22c55e" padding (32, 12) text_size 26 text_color "#ffffff"

label minigame_barrier_rhythm:
    $ _st_rhythm = BarrierRhythmState()
    play music bgm_battle fadeout 0.3 fadein 0.3
    call screen minigame_rhythm_screen(_st_rhythm)
    $ minigame_rhythm_won = bool(_return)
    if minigame_rhythm_won:
        $ add_affinity("friend", 2)
    return
