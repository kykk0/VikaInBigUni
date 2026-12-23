testsuite story_paths:
    before testcase:
        run SetVariable("helped_student", False)
        run SetVariable("yuji_trust", False)
        run SetVariable("darya_rivalry", False)
        run SetVariable("childhood_bond", False)
        run SetVariable("campus_curiosity", False)
        run SetVariable("found_club_emblem", False)
        run SetVariable("minigame_map_won", False)
        run SetVariable("minigame_lab_won", False)
        run SetVariable("minigame_memory_won", False)
        run SetVariable("minigame_library_won", False)
        run SetVariable("minigame_clock_won", False)
        run SetVariable("affinity_yuji", 0)
        run SetVariable("affinity_friend", 0)
        run SetVariable("affinity_darya", 0)
        run SetVariable("mystery_points", 0)
        run SetVariable("vika_outfit", "casual")
        run Jump("start")

    testcase path_1_full_interactive:
        # Гардероб Вики — смена на праздничный наряд
        advance until screen "wardrobe_choice_screen"
        click "Праздничный"
        click "Подтвердить наряд"
        assert eval (vika_outfit == "festive")
        # 1. Мини-игра «Навигатор по Бауманке»
        advance until screen "choice"
        click "Помочь разобраться с маршрутом"
        advance until screen "minigame_map_screen"
        click "Главная парадная лестница (вверх на 2 этаж)"
        click "Стеклянный переход → Южное крыло"
        click "Южная лестница на 3 этаж"
        click "Чётная сторона вглубь коридора (310 → 314-Ю)"
        click "Продолжить"
        # 2. Знакомство с Юдзи + Мини-игра «Практикум с Юдзи»
        advance until screen "choice"
        click "Поблагодарить Юдзи лично"
        advance until screen "minigame_lab_screen"
        click "3. Время полёта t = 4.5 килограмма"
        click "3. total = i"
        click "4. 100 / (5 * 2) = 40"
        click "Продолжить"
        # 3. Вызов Дарьи + Мини-игра «Вызов Дарьи»
        advance until screen "choice"
        click "Принять вызов"
        advance until screen "minigame_memory_screen"
        click "Пропустить"
        # 4. Друг детства
        advance until screen "choice"
        click "Провести свободный час с другом"
        # Смена наряда на новый учебный день
        advance until screen "wardrobe_choice_screen"
        click "Прогулочный"
        click "Подтвердить наряд"
        assert eval (vika_outfit == "street")
        # 5. Библиотека + Мини-игра «Поиск книг»
        advance until screen "minigame_library_screen"
        click "Теоретическая механика"
        click "Алгоритмы и графы"
        click "Архив истории кампуса"
        click "Продолжить"
        advance until screen "choice"
        click "Расспросить о легендах"
        # 6. Старое крыло + Мини-игра «Сбой времени»
        advance until screen "choice"
        click "Осмотреть стену возле часов"
        advance until screen "minigame_clock_screen"
        click "Пропустить"
        advance until "За дверью пустой аудитории раздался глухой звук. Я остановилась, положив руку на ручку."
        assert eval (helped_student == True)
        assert eval (minigame_map_won == True)
        assert eval (minigame_lab_won == True)
        assert eval (minigame_library_won == True)
        assert eval (affinity_yuji == 2)
        assert eval (affinity_friend == 2)
        assert eval (affinity_darya == 1)
        assert eval (mystery_points == 2)
        assert eval (yuji_trust == True)
        assert eval (darya_rivalry == True)
        assert eval (childhood_bond == True)
        assert eval (campus_curiosity == True)
        assert eval (found_club_emblem == True)

    testcase path_2_alt_choices:
        advance until screen "wardrobe_choice_screen"
        click "Прогулочный"
        click "Подтвердить наряд"
        assert eval (vika_outfit == "street")
        advance until screen "choice"
        click "Поспешить на свою пару"
        advance until screen "choice"
        click "Не задерживать его"
        advance until screen "minigame_lab_screen"
        click "Пропустить"
        advance until screen "choice"
        click "Отнестись к предложению спокойно"
        advance until screen "choice"
        click "Присоединиться к одногруппникам"
        advance until screen "wardrobe_choice_screen"
        click "Повседневный"
        click "Подтвердить наряд"
        advance until screen "minigame_library_screen"
        click "Пропустить"
        advance until screen "choice"
        click "Вернуться к поискам"
        advance until screen "choice"
        click "Вернуться к лестнице"
        advance until "За дверью пустой аудитории раздался глухой звук. Я остановилась, положив руку на ручку."
        assert eval (helped_student == False)
        assert eval (yuji_trust == False)
        assert eval (darya_rivalry == False)
        assert eval (childhood_bond == False)
        assert eval (campus_curiosity == False)
        assert eval (found_club_emblem == False)
