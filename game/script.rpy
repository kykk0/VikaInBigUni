# Основной сценарий демоверсии «Вика в большом университете» (до призыва)
# Сюжет и концовка сохранены; интегрированы гардероб, симпатия, галерея, массовка и 5 мини-игр

default yuji_trust = False
default childhood_bond = False
default darya_rivalry = False
default campus_curiosity = False
default found_club_emblem = False
default helped_student = False
default location_name = ""

label main_menu:
    call screen main_menu
    return

label start:
    $ current_speaker = None
    show screen location_label
    jump arrival

# =============================================================================
# СЦЕНА 1: ПРИБЫТИЕ В УНИВЕРСИТЕТ (+ гардероб + мини-игра 1 «Навигатор»)
# =============================================================================
label arrival:
    $ ambient_mode = "autumn"
    $ location_name = "Кампус · утро"
    play music bgm_campus_morning fadeout 0.6 fadein 0.8
    scene bg university_exterior with fade_scene
    call choose_vika_outfit
    show vika neutral at enter_center
    "Осень 2033 года. Впервые я стояла перед университетом как его студентка."
    "Люди входили в корпус с таким видом, будто точно знали, куда идут. Мне пока оставалось надеяться на указатели."

    $ ambient_mode = "sunlight"
    $ location_name = "Учебный корпус · утро"
    play sound sfx_footsteps
    scene bg university_corridor with fade_scene
    show vika neutral at enter_left(0.26)
    show freshman neutral at enter_right(0.74)
    "Я сверилась с расписанием и остановилась на развилке. Рядом другой первокурсник тоже изучал таблички."
    play sound sfx_paper
    s "Здесь написано, что нужная аудитория направо. Но на схеме она вроде бы слева."
    show vika surprised at pos_left, anim_hop
    "Мы одновременно показали в разные стороны. Потом снова посмотрели на указатели, словно они могли передумать."

    menu:
        "Помочь разобраться с маршрутом":
            $ helped_student = True
            show vika determined at pos_left, anim_nod
            v "Давай сначала найдём номер корпуса на схеме."
            call minigame_campus_map
            show vika smile at pos_left
            show freshman neutral at pos_right, anim_nod
            if minigame_map_won:
                "Вместе мы разобрали схему этажей и без единой лишней петли вышли к нужной лестнице."
            else:
                "Вместе мы заметили, что читали планы разных этажей. Теперь хотя бы было понятно, какую лестницу искать."
            s "Спасибо. Я уже собирался обойти всё здание."
            hide freshman at exit_right
            pause 0.35
        "Поспешить на свою пару":
            show vika neutral at pos_left
            v "Я сама пока не уверена. Удачи с поисками!"
            hide vika at exit_left
            pause 0.30
            "Я выбрала лестницу по расписанию и поспешила наверх, надеясь, что не ошиблась."

    show vika neutral at pos_center
    "На стене у входа висела афиша необычного студенческого мероприятия. Я задержалась у неё на секунду, но решила вернуться позже."

    $ location_name = "Аудитория · утро"
    play sound sfx_bell
    play music bgm_daily_life fadeout 0.8 fadein 0.8
    scene bg classroom with fade_scene
    show vika neutral at enter_left(0.28)
    "Аудитория всё-таки нашлась. Я вошла вместе с другими первокурсниками и выбрала свободное место."
    if helped_student:
        show freshman neutral at enter_right(0.75)
        show freshman neutral at pos_right, anim_nod
        show vika smile at pos_left
        "Тот самый первокурсник заметил меня и коротко кивнул: значит, он тоже добрался."
        hide freshman with dissolve_fast
    "До начала занятия оставалось несколько минут. Чужие голоса постепенно перестали казаться сплошным шумом."
    jump yuji_scene

# =============================================================================
# СЦЕНА 2: ЗНАКОМСТВО С ЮДЗИ (+ мини-игра 2 «Лабораторная с Юдзи»)
# =============================================================================
label yuji_scene:
    $ ambient_mode = "sunlight"
    $ location_name = "Учебный корпус · первая неделя"
    play sound sfx_footsteps
    scene bg university_corridor with fade_scene
    show vika worried at enter_left(0.26)
    "Через несколько дней я снова перепутала направление перехода между аудиториями. В расписании всё выглядело гораздо понятнее."
    show yudzi neutral at enter_right(0.74)
    "Парень из нашей группы, с длинной чёлкой и наушниками, остановился рядом."
    y "Тебе в другой корпус. Через переход и вниз на этаж."
    show vika surprised at pos_left, anim_hop
    v "А ты откуда знаешь, куда мне?"
    show yudzi neutral at pos_right
    y "Мы на одной паре."
    play sound sfx_paper
    show vika neutral at pos_left
    "Он показал на расписание у меня в руках и уже собрался уходить."

    menu:
        "Поблагодарить Юдзи лично":
            $ yuji_trust = True
            $ add_affinity("yuji", 1)
            show vika smile at pos_left, anim_nod
            v "Спасибо. Ты Юдзи, да? Я Вика."
            show yudzi smile at pos_right
            y "Да. Не за что."
            show yudzi neutral at pos_mid_right
            "Он чуть отвёл взгляд, но дождался, пока я найду переход."
        "Не задерживать его":
            show vika neutral at pos_left, anim_nod
            v "Поняла. Спасибо."
            show yudzi neutral at pos_right, anim_nod
            y "Угу."
            hide yudzi at exit_right
            pause 0.35
            "Он кивнул и пошёл дальше. Я отправилась следом, соблюдая указанное направление."

    $ location_name = "Аудитория · занятие"
    play sound sfx_bell
    scene bg classroom with fade_scene
    show vika worried at pos_left with dissolve_fast
    show yudzi neutral at pos_right with dissolve_fast
    "На практическом занятии нам досталась общая задача. Я несколько раз перечитала условие, пытаясь понять, с чего начать."
    show yudzi neutral at pos_mid_right
    y "Если сначала проверить исходные данные, дальше будет проще."
    call minigame_yuji_lab
    show vika neutral at pos_mid_left
    "Юдзи объяснил свой ход коротко, но понятно. Я проверила следующую часть, и вместе мы довели работу до результата."
    show vika smile at pos_mid_left, anim_nod
    v "Так действительно понятнее."
    show yudzi smile at pos_mid_right
    y "Ты сама заметила ошибку в конце."
    show yudzi neutral at pos_right
    "После занятия он убрал записи и надел наушники. Я не стала требовать продолжения разговора."
    jump darya_scene

# =============================================================================
# СЦЕНА 3: СТОЛОВАЯ И ВЫЗОВ ДАРЬИ (+ мини-игра 3 «Битва памяти»)
# =============================================================================
label darya_scene:
    $ ambient_mode = "none"
    $ location_name = "Столовая · первая неделя"
    play sound sfx_chatter
    scene bg cafeteria with fade_scene
    show vika neutral at enter_left(0.18)
    show darya neutral at enter_center
    show yudzi neutral at enter_right(0.84)
    "За обедом несколько человек из группы сдвинули стулья к одному столу. Дарья Уруковна быстро сделала так, что разговаривали уже почти все."
    show darya smirk at pos_center, anim_lean_in
    if vika_outfit == "festive":
        d "Ого, Вика, какой нарядный кардиган! Ты сегодня на пару или сразу на обложку студгазеты?"
        show vika smile at pos_far_left
    elif vika_outfit == "street":
        d "Оливковый стиль — уютно, Вика. Посмотрим, поможет ли это с памятью."
    d "Давайте проверим, кто успел запомнить имена. Я начну, а Вика пусть попробует лучше."
    show vika surprised at pos_far_left
    "Она улыбнулась мне с вызовом. Несколько человек повернулись в нашу сторону."

    menu:
        "Принять вызов":
            $ darya_rivalry = True
            $ add_affinity("darya", 1)
            show vika determined at pos_far_left, anim_hop
            v "Хорошо. Но если ошибусь, ты тоже отвечаешь."
            call minigame_darya_memory
            if minigame_memory_won:
                show vika smile at pos_far_left, anim_hop
                show darya shocked at pos_center, anim_shake
                "Я без запинки назвала всех за столом, и Дарья даже на секунду потеряла самообладание."
                show darya smirk at pos_center
                d "Ладно, впечатляет. Но реванш ещё впереди."
            else:
                show vika neutral at pos_far_left
                show darya smirk at pos_center, anim_lean_in
                "Я назвала тех, с кем уже успела познакомиться, и запнулась на одном имени. Дарья уверенно продолжила, но вскоре тоже попросила подсказку."
                d "Ладно, ничья. Пока что."
        "Отнестись к предложению спокойно":
            show vika smile at pos_far_left
            v "Лучше пусть каждый сам представится ещё раз. Так я точно никого не перепутаю."
            show darya neutral at pos_center, anim_nod
            "Дарья на миг задумалась, потом согласилась и первой назвала себя. За столом последовали остальные."
            show darya smirk at pos_center
            d "Соревнование можно устроить и в другой раз."

    show darya neutral at pos_mid_right
    "Дарья обратилась к Юдзи, который до этого молча ел."
    d "А ты всех запомнил? Или просто наблюдаешь?"
    show yudzi neutral at pos_far_right
    y "Почти всех."
    show darya smirk at pos_mid_right, anim_lean_in
    d "Значит, в следующий раз ты тоже участвуешь."
    show darya neutral at pos_center
    "Юдзи не ответил сразу. Дарья вернулась к разговору с остальными, а я поняла, что с ней мне ещё предстоит найти общий язык."
    jump friend_scene

# =============================================================================
# СЦЕНА 4: ВСТРЕЧА С ДРУГОМ ДЕТСТВА ВО ДВОРЕ
# =============================================================================
label friend_scene:
    $ ambient_mode = "autumn"
    $ location_name = "Университетский двор · день"
    play music bgm_campus_morning fadeout 0.8 fadein 0.8
    scene bg university_exterior with fade_scene
    show vika neutral at enter_left(0.26)
    "Во дворе меня окликнули. Я обернулась и увидела друга детства."
    show friend smile at enter_right(0.74)
    show vika surprised at pos_left, anim_hop
    v "Ты тоже здесь учишься?"
    show friend smile at pos_mid_right, anim_hop
    f "На другом факультете. Вот это встреча! Как тебе университет?"
    show vika smile at pos_mid_left
    "Разговор завязался легко, хотя теперь нам обоим было что рассказать о новом месте. Он говорил открыто и с интересом расспрашивал меня о группе."
    v "Пока учусь находить аудитории и запоминать людей."
    show friend neutral at pos_mid_right
    f "Если захочешь, можем как-нибудь вместе осмотреться."
    "Он упомянул, что слышал на своём факультете истории о бывшей председательнице студсовета. Проверить их никто не мог, но рассказывали охотно."

    menu:
        "Провести свободный час с другом":
            $ childhood_bond = True
            $ add_affinity("friend", 1)
            play music bgm_romance fadeout 0.8 fadein 0.8
            show vika smile at pos_mid_left
            show friend smile at pos_mid_right
            "Мы прошлись по двору и поговорили об учёбе. Было приятно увидеть знакомого человека среди стольких новых лиц."
            show friend smile at pos_mid_right, anim_nod
            f "Давай не теряться. Кстати, до пары пять минут — успеем ворваться в буфет за кофе до очереди?!"
            show vika smile at pos_mid_left, anim_hop
            v "Вызов принят, побежали!"
            call minigame_coffee_rush
            play music bgm_romance fadeout 0.6 fadein 0.6
        "Присоединиться к одногруппникам":
            show vika neutral at pos_mid_left
            v "Я обещала встретиться с ребятами из группы в буфете. Увидимся ещё?"
            show friend smile at pos_mid_right, anim_nod
            f "Конечно. Удачи прорваться через очередь!"
            hide friend at exit_right
            pause 0.35
            "Он дружелюбно помахал мне, а я рванула в столовую, где до звонка оставались считанные секунды."
            call minigame_coffee_rush
            play music bgm_campus_morning fadeout 0.6 fadein 0.6
    jump campus_week

# =============================================================================
# СЦЕНА 5: УЧЕБНАЯ НЕДЕЛЯ (+ мини-игра 4 «Поиск книг в библиотеке»)
# =============================================================================
label campus_week:
    $ ambient_mode = "sunlight"
    $ location_name = "Аудитория · следующий день"
    play sound sfx_bell
    play music bgm_daily_life fadeout 0.8 fadein 0.8
    scene bg classroom with fade_scene
    call choose_vika_outfit
    show vika neutral at pos_far_left with dissolve_fast
    show teacher strict at enter_center
    show yudzi neutral at pos_far_right with dissolve_fast
    "Учебные дни стали отличаться друг от друга не только номерами аудиторий. Появились задания, сроки и люди, у которых можно было уточнить непонятное."
    show teacher strict at pos_center, anim_lean_in
    teacher "Разберитесь с материалом вместе. На следующем занятии обсудим результаты."
    hide teacher with dissolve_fast
    play sound sfx_paper
    show vika neutral at pos_mid_left
    show yudzi neutral at pos_mid_right
    "Я сверила свои записи с записями Юдзи. В одном месте мы поняли задание по-разному, поэтому ещё раз обратились к условию."
    if yuji_trust:
        show yudzi smile at pos_mid_right, anim_nod
        y "Похоже, ты была права насчёт этого пункта."
        show vika smile at pos_mid_left
        v "А ты заметил то, что я пропустила. Запишем оба?"
    else:
        show vika neutral at pos_mid_left
        v "Здесь, кажется, нужна ещё одна проверка."
        show yudzi neutral at pos_mid_right, anim_nod
        y "Да. Давай посмотрим."
    "К концу занятия у нас был общий план. Следующую часть каждый должен был подготовить самостоятельно."

    $ ambient_mode = "none"
    $ location_name = "Столовая · другой день"
    play sound sfx_chatter
    scene bg cafeteria with fade_scene
    show vika neutral at pos_far_left with dissolve_fast
    show darya neutral at pos_center with dissolve_fast
    show classmate neutral at enter_right(0.84)
    "За обедом разговор зашёл об университетских легендах. Одногруппник уверял, что где-то существует Гранит науки."
    show darya annoyed at pos_center
    d "И что это такое?"
    show classmate neutral at pos_far_right, anim_nod
    student "Зависит от того, кто рассказывает. Некоторые говорят, что зверь."
    show darya smirk at pos_center
    "Дарья выразительно подняла брови. Проверить эту историю никто за столом не вызвался."
    if darya_rivalry:
        show darya smirk at pos_center, anim_lean_in
        d "Вика, в следующий раз можем выяснить, кто первым найдёт свидетеля."
        show vika smile at pos_far_left
        v "Сначала убедимся, что свидетель вообще существует."
    else:
        show darya neutral at pos_center
        d "Интересно, сколько у этой истории версий."
        show vika neutral at pos_far_left
        v "Наверное, не меньше, чем слушателей."
    "Вспомнили и меч Ладожской улицы — ещё одну историю, которая с каждым рассказом, похоже, обрастала подробностями."

    $ ambient_mode = "sunlight"
    $ location_name = "Библиотека · конец недели"
    play sound sfx_page_turn
    scene bg library with fade_scene
    show vika neutral at enter_left(0.28)
    "В библиотеке я искала материалы для задания. Между полками встретила друга детства: он тоже пришёл за учебными материалами."
    show friend smile at enter_right(0.72)
    if childhood_bond:
        show friend smile at pos_right, anim_nod
        f "Наша прогулка всё-таки помогла? Библиотеку ты нашла."
        show vika smile at pos_left
        v "Нашла. Теперь осталось нужную книгу."
    else:
        show friend smile at pos_right, anim_hop
        f "Привет! Как дела у твоей группы?"
        show vika neutral at pos_left
        v "Потихоньку знакомимся. А я пытаюсь найти материалы."
    call minigame_library_search
    show friend neutral at pos_mid_right
    "Пока мы искали нужную полку, он пересказал ещё одну версию истории о студсовете. Затем вспомнил байку о прогульщике, которого называли Unknown."

    menu:
        "Расспросить о легендах":
            $ campus_curiosity = True
            $ add_mystery(1)
            show vika surprised at pos_left
            v "Откуда вообще берутся эти истории?"
            show friend neutral at pos_mid_right
            f "Наверное, кто-то рассказывает одному человеку, тот — другому. А потом уже трудно понять, с чего всё началось."
            show vika determined at pos_left
            "Я решила запомнить имена: возможно, когда-нибудь услышу другие версии."
        "Вернуться к поискам":
            show vika neutral at pos_left
            v "Истории интересные, но мне сначала нужно закончить задание."
            show friend smile at pos_mid_right, anim_nod
            f "Тогда ищем. Поболтать ещё успеем."
    play sound sfx_page_turn
    "Мы нашли нужный раздел. Я взяла материалы и вернулась к работе; библиотека постепенно пустела."
    jump strange_room

# =============================================================================
# СЦЕНА 6: СТАРОЕ КРЫЛО (+ мини-игра 5 «Сбой времени»)
# =============================================================================
label strange_room:
    $ ambient_mode = "mystery"
    $ location_name = "Старое крыло · вечер"
    $ unlock_cg("cg_old_wing_clock")
    play music bgm_mystery_wing fadeout 1.0 fadein 1.2
    play sound sfx_footsteps
    scene bg old_wing with fade_scene
    show vika neutral at enter_left(0.30)
    "Позже в расписании появилось занятие в кабинете старого крыла. Я проверила номер дважды и отправилась туда."
    show vika worried at pos_center
    "Коридор был почти пуст. Кабинет, который я искала, оказался закрыт. Я решила проверить, не ошиблась ли этажом."
    play sound sfx_footsteps
    "Лестница вывела меня к незнакомому переходу. По моим подсчётам я должна была оказаться у другого коридора."
    play sound sfx_clock_tick
    "Часы на стене показывали вечер. На следующих часах дата не совпадала с сегодняшней. Я остановилась."
    play sound sfx_anomaly
    scene cg old_wing_clock with flash_anomaly

    menu:
        "Осмотреть стену возле часов":
            $ found_club_emblem = True
            $ add_mystery(1)
            call minigame_clock_anomaly
            scene bg old_wing with dissolve_fast
            show vika worried at pos_left
            if minigame_clock_won:
                "Как только стрелки на мгновение замерли, свет лёг на потемневшую табличку — под слоем пыли проступила старая эмблема студенческого кружка. Название разобрать не удалось."
            else:
                "На потемневшей табличке я заметила старую эмблему студенческого кружка. Название разобрать не удалось."
        "Вернуться к лестнице":
            scene bg old_wing with dissolve_fast
            show vika worried at pos_left
            "Я решила вернуться тем же путём, пока окончательно не заблудилась."

    if campus_curiosity and found_club_emblem:
        "Мне вспомнились библиотечные рассказы. Но одна старая эмблема ещё ничего не доказывала."

    play sound sfx_footsteps
    show yudzi surprised at enter_right(0.76)
    "В конце коридора появился Юдзи. Он остановился, заметив меня."
    show yudzi surprised at pos_right, anim_hop
    y "Вика? Что ты здесь делаешь?"
    show vika worried at pos_left
    v "Ищу занятие. А ещё пытаюсь понять, куда ведёт эта лестница."
    show yudzi determined at step_closer(0.62)
    "Он взглянул на часы и быстро перевёл взгляд на меня."
    y "Пойдём отсюда. Сейчас."
    show vika worried at pos_left, anim_shake
    v "Ты знаешь, что здесь происходит?"
    show yudzi worried at pos_mid_right
    y "Не хочу, чтобы ты тут оставалась. Объяснить пока не могу."
    "Его ответ не успокоил меня. Но оставаться одной в пустом коридоре хотелось ещё меньше."
    if yuji_trust:
        "Я вспомнила, как он помог мне с маршрутом. На этот раз я тоже пошла за ним, хотя вопросов стало больше."
    else:
        "Я последовала за ним, стараясь запомнить дорогу обратно."
    hide vika at exit_left
    hide yudzi at exit_left
    pause 0.40
    "У выхода старое крыло выглядело почти обычно. Только в расписании на моём экране нужное занятие больше не отображалось."
    jump threshold

# =============================================================================
# СЦЕНА 7: ПОРОГ ПЕРЕД ПРИЗЫВОМ (концовка пролога не изменена)
# =============================================================================
label threshold:
    $ ambient_mode = "mystery"
    $ location_name = "Учебный корпус · поздний вечер"
    scene bg old_wing with fade_scene
    show vika worried at pos_left with dissolve_fast
    show yudzi worried at pos_right with dissolve_fast
    "Уже у выхода я обнаружила, что забыла в аудитории свои записи. Утром они понадобятся на занятии."
    v "Мне нужно ненадолго вернуться. Я оставила тетрадь."
    show yudzi worried at pos_mid_right
    "Юдзи на секунду замешкался, затем посмотрел в сторону старого крыла."
    y "Будь осторожна. Если что-то покажется странным — уходи."
    hide yudzi at exit_right
    pause 0.35

    play sound sfx_footsteps
    scene bg old_classroom with fade_scene
    show vika worried at enter_center
    "Я вернулась в корпус. Вечерняя тишина теперь казалась совсем другой, чем прежде."
    play sound sfx_door_thud
    show vika surprised at pos_center, anim_shake
    show bg old_classroom at shake_camera
    "За дверью пустой аудитории раздался глухой звук. Я остановилась, положив руку на ручку."

    $ unlock_ending("end_prolog")
    jump act2_summon
