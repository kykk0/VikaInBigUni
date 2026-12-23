testsuite story_paths:
    before testcase:
        run SetVariable("helped_student", False)
        run SetVariable("yuji_trust", False)
        run SetVariable("darya_rivalry", False)
        run SetVariable("childhood_bond", False)
        run SetVariable("campus_curiosity", False)
        run SetVariable("found_club_emblem", False)
        run Jump("start")
    testcase path_1:
        advance until screen "choice"
        click "Помочь разобраться с маршрутом"
        advance until screen "choice"
        click "Поблагодарить Юдзи лично"
        advance until screen "choice"
        click "Принять вызов"
        advance until screen "choice"
        click "Провести свободный час с другом"
        advance until screen "choice"
        click "Расспросить о легендах"
        advance until screen "choice"
        click "Осмотреть стену возле часов"
        advance until "За дверью пустой аудитории раздался глухой звук. Я остановилась, положив руку на ручку."
        assert eval (helped_student == True)
        assert eval (yuji_trust == True)
        assert eval (darya_rivalry == True)
        assert eval (childhood_bond == True)
        assert eval (campus_curiosity == True)
        assert eval (found_club_emblem == True)
    testcase path_2:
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
