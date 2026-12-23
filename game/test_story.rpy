testsuite story_paths:
    before testcase:
        run SetVariable("helped_student", False)
        run SetVariable("yuji_trust", False)
        run SetVariable("darya_rivalry", False)
        run SetVariable("childhood_bond", False)
        run SetVariable("campus_curiosity", False)
        run SetVariable("found_club_emblem", False)
        run SetVariable("minigame_map_won", False)
        run SetVariable("minigame_memory_won", False)
        run SetVariable("minigame_clock_won", False)
        run Jump("start")

    testcase path_1_with_minigames:
        # 1. Выбор + полное прохождение мини-игры «Навигатор по Бауманке»
        advance until screen "choice"
        click "Помочь разобраться с маршрутом"
        advance until screen "minigame_map_screen"
        click "Главная парадная лестница (вверх на 2 этаж)"
        click "Стеклянный переход → Южное крыло"
        click "Южная лестница на 3 этаж"
        click "Чётная сторона вглубь коридора (310 → 314-Ю)"
        click "Продолжить"
        # 2. Знакомство с Юдзи
        advance until screen "choice"
        click "Поблагодарить Юдзи лично"
        # 3. Вызов Дарьи + вход в мини-игру «Битва памяти» и пропуск для стабильного теста
        advance until screen "choice"
        click "Принять вызов"
        advance until screen "minigame_memory_screen"
        click "Пропустить"
        # 4. Друг детства
        advance until screen "choice"
        click "Провести свободный час с другом"
        # 5. Библиотека
        advance until screen "choice"
        click "Расспросить о легендах"
        # 6. Старое крыло + мини-игра «Сбой времени»
        advance until screen "choice"
        click "Осмотреть стену возле часов"
        advance until screen "minigame_clock_screen"
        click "Пропустить"
        advance until "За дверью пустой аудитории раздался глухой звук. Я остановилась, положив руку на ручку."
        assert eval (helped_student == True)
        assert eval (minigame_map_won == True)
        assert eval (yuji_trust == True)
        assert eval (darya_rivalry == True)
        assert eval (childhood_bond == True)
        assert eval (campus_curiosity == True)
        assert eval (found_club_emblem == True)

    testcase path_2_alt_choices:
        advance until screen "choice"
        click "Поспешить на свою пару"
        advance until screen "choice"
        click "Не задерживать его"
        advance until screen "choice"
        click "Отнестись к предложению спокойно"
        advance until screen "choice"
        click "Присоединиться к одногруппникам"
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
