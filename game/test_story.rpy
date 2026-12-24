testsuite story_paths:
    before testcase:
        run SetVariable("helped_student", False)
        run SetVariable("yuji_trust", False)
        run SetVariable("darya_rivalry", False)
        run SetVariable("childhood_bond", False)
        run SetVariable("campus_curiosity", False)
        run SetVariable("found_club_emblem", False)
        run SetVariable("kalina_empathy", False)
        run SetVariable("saber_opened_up", False)
        run SetVariable("alliance_darya", False)
        run SetVariable("saved_sergei_data", False)
        run SetVariable("spared_kalina", False)
        run SetVariable("minigame_map_won", False)
        run SetVariable("minigame_lab_won", False)
        run SetVariable("minigame_memory_won", False)
        run SetVariable("minigame_library_won", False)
        run SetVariable("minigame_clock_won", False)
        run SetVariable("minigame_duel_won", False)
        run SetVariable("minigame_debate_won", False)
        run SetVariable("minigame_matrix_won", False)
        run SetVariable("minigame_cipher_won", False)
        run SetVariable("minigame_coffee_won", False)
        run SetVariable("minigame_summon_won", False)
        run SetVariable("minigame_assassin_won", False)
        run SetVariable("minigame_granit_won", False)
        run SetVariable("minigame_archer_won", False)
        run SetVariable("minigame_hack_won", False)
        run SetVariable("minigame_rhythm_won", False)
        run SetVariable("affinity_animechnik", 0)
        run SetVariable("affinity_yuji", 0)
        run SetVariable("affinity_friend", 0)
        run SetVariable("affinity_darya", 0)
        run SetVariable("mystery_points", 0)
        run SetVariable("vika_outfit", "casual")

    # 1. Проверка реального сохранения и загрузки из игры (как живой игрок)
    testcase save_and_load_works:
        click "Начать"
        advance until screen "wardrobe_choice_screen"
        click "Подтвердить наряд"
        advance until screen "choice"
        click "Сохранить"
        assert screen "save"
        click "1"
        click "Ячейка 1"
        if screen "confirm":
            click "Да"
        assert eval (renpy.can_load("1-1"))
        click "Главное меню"
        if screen "confirm":
            click "Да"
        assert screen "main_menu"
        click "Загрузить"
        assert screen "load"
        click "1"
        click "Ячейка 1"
        assert screen "choice"
        assert eval (location_name != "")

    # 2. Проверка переходов по главам из меню паузы и главного меню
    testcase chapter_select_works:
        click "Сохранить"
        assert screen "save"
        click "Главное меню"
        if screen "confirm":
            click "Да"
        assert screen "main_menu"
        click "Главы"
        assert screen "chapters"
        click "Акт II"
        click "Глава 4 · Призыв Сейбера"
        advance until screen "minigame_summon_screen"
        click "Пропустить"
        advance until screen "choice"
        click "Сохранить"
        assert screen "save"
        click "Главы"
        assert screen "chapters"
        click "Акт IV · Финалы"
        click "Развилка · Выбор любого рута"
        if screen "confirm":
            click "Да"
        advance until screen "choice"
        assert eval (saved_sergei_data == True and mystery_points >= 4)

    # 3. Полное прохождение с пролога до Истинного мистического финала (проверяет все 4 акта и мини-игры!)
    testcase full_run_true_mystery:
        run Jump("start")
        advance until screen "wardrobe_choice_screen"
        click "Праздничный"
        click "Подтвердить наряд"
        assert eval (vika_outfit == "festive")
        # Сцена 1 + Навигатор
        advance until screen "choice"
        click "Помочь разобраться с маршрутом"
        advance until screen "minigame_map_screen"
        click "Главная парадная лестница (вверх на 2 этаж)"
        click "Стеклянный переход → Южное крыло"
        click "Южная лестница на 3 этаж"
        click "Чётная сторона вглубь коридора (310 → 314-Ю)"
        click "Продолжить"
        # Сцена 2 + Практикум
        advance until screen "choice"
        click "Поблагодарить Юдзи лично"
        advance until screen "minigame_lab_screen"
        click "3. Время полёта t = 4.5 килограмма"
        click "3. total = i"
        click "4. 100 / (5 * 2) = 40"
        click "Продолжить"
        # Сцена 3 + Вызов Дарьи
        advance until screen "choice"
        click "Принять вызов"
        advance until screen "minigame_memory_screen"
        click "Пропустить"
        # Сцена 4 + Кофе-раш
        advance until screen "choice"
        click "Провести свободный час с другом"
        advance until screen "minigame_coffee_screen"
        click "Пропустить"
        # Сцена 5 + 2-й гардероб + Читальный зал
        advance until screen "wardrobe_choice_screen"
        click "Прогулочный"
        click "Подтвердить наряд"
        advance until screen "minigame_library_screen"
        click "Теоретическая механика"
        click "Алгоритмы и графы"
        click "Архив истории кампуса"
        click "Продолжить"
        advance until screen "choice"
        click "Расспросить о легендах"
        # Сцена 6 + Сбой времени
        advance until screen "choice"
        click "Осмотреть стену возле часов"
        advance until screen "minigame_clock_screen"
        click "Пропустить"
        # АКТ II: Призыв (+ Мега-кликер) + Калина (Огненный пенальти) + Юдзи/Ассассин (+ Не моргай)
        advance until screen "minigame_summon_screen"
        click "⚡ СТАБИЛИЗИРОВАТЬ! ⚡"
        click "Пропустить"
        advance until screen "choice"
        click "Спросить прямо, во что она влипла"
        advance until screen "choice"
        click "Отнестись к его словам без насмешки"
        advance until screen "minigame_duel_screen"
        click "Пропустить"
        advance until screen "choice"
        click "Запомнить историю Калины — возможно, с ним можно договориться"
        advance until screen "minigame_assassin_screen"
        click "Пропустить"
        advance until screen "choice"
        click "Принять перемирие и упрекнуть Юдзи за скрытность"
        # АКТ III: Дарья/Райдер (+ Турбо-Гранит) + Лансер (Пролом устава) + Арчер (+ Снайпер) + Пре-рейд + Штурм Unknown (Матрица)
        advance until screen "minigame_granit_screen"
        click "Пропустить"
        advance until screen "choice"
        click "Предложить Дарье и Райдеру временный союз против утечек времени"
        advance until screen "minigame_debate_screen"
        click "След. →"
        click "След. →"
        click "Улика Б: Приказ Копья против Мастера"
        click "ВОЗРАЗИТЬ!"
        click "Продолжить"
        advance until screen "minigame_archer_screen"
        click "Пропустить"
        advance until screen "wardrobe_choice_screen"
        click "Праздничный"
        click "Подтвердить наряд"
        advance until screen "choice"
        click "Поговорить с Анимечником"
        advance until screen "minigame_matrix_screen"
        click "Пропустить"
        advance until screen "choice"
        click "Сохранить архив Сергея ради расследования Первой войны"
        # Развилка -> Истинный финал + Протокол 2013
        advance until screen "choice"
        click "Раскрыть тайну создателя 2013 года и сломать цикл (Мистический путь)"
        advance until screen "minigame_cipher_screen"
        click "Пропустить"
        advance until "Истинный мистический финал: Конец цикла 2013–2033"
        assert eval (minigame_map_won == True)
        assert eval (minigame_lab_won == True)
        assert eval (minigame_library_won == True)
        assert eval (minigame_debate_won == True)
        assert eval (saved_sergei_data == True)
        assert eval ("cg_true_ending" in persistent.unlocked_cgs)
        assert eval ("end_true_mystery" in persistent.unlocked_endings)

    # 2. Рут А — Романтический финал Анимечника (включая спасение Калины и ритуал меча!)
    testcase route_a_animechnik_good:
        run SetVariable("kalina_empathy", True)
        run SetVariable("saved_sergei_data", True)
        run SetVariable("saber_opened_up", True)
        run SetVariable("affinity_animechnik", 4)
        run Jump("route_animechnik")
        advance until screen "choice"
        click "Отпустить Калину с миром"
        advance until screen "minigame_cipher_screen"
        click "Пропустить"
        advance until "Романтический финал 1: Меч Ладожской улицы"
        assert eval (spared_kalina == True)
        assert eval ("end_rom_animechnik" in persistent.unlocked_endings)

    # 3. Рут Б — Романтический финал Юдзи (+ Хакер-спидран)
    testcase route_b_yuji_good:
        run SetVariable("yuji_trust", True)
        run SetVariable("affinity_yuji", 4)
        run Jump("route_yuji")
        advance until screen "minigame_hack_screen"
        click "Пропустить"
        advance until "Романтический финал 2: Тишина вдвоём"
        assert eval ("end_rom_yuji" in persistent.unlocked_endings)

    # 4. Рут В — Романтический финал Друга детства (+ Ритм-прорыв)
    testcase route_c_friend_good:
        run SetVariable("childhood_bond", True)
        run SetVariable("affinity_friend", 4)
        run Jump("route_friend")
        advance until screen "minigame_rhythm_screen"
        click "УДАР (D)"
        click "Пропустить"
        advance until "Романтический финал 3: Взрослый выбор"
        assert eval ("end_rom_friend" in persistent.unlocked_endings)

    # 5. Нейтральный финал 1 (обычный семестр) и Нейтральный финал 2 (после бури)
    testcase neutral_endings_reachable:
        run Jump("act3_crossroads")
        advance until screen "choice"
        click "Отказаться от борьбы за тубус и выбрать спокойную жизнь (Нейтральный путь)"
        advance until "Нейтральный финал 1: Обычный семестр"
        assert eval ("end_neutral_1" in persistent.unlocked_endings)
        run SetVariable("saved_sergei_data", False)
        run SetVariable("kalina_empathy", True)
        run Jump("route_animechnik")
        advance until screen "choice"
        click "Отпустить Калину с миром"
        advance until "Нейтральный финал 2: После бури"
        assert eval ("end_neutral_2" in persistent.unlocked_endings)
