# АКТ III: Остальные легенды (Дарья/Райдер, Друг детства/Лансер, Преподавательница/Арчер) и Штурм базы Unknown

default alliance_darya = False
default saved_sergei_data = False
default pre_raid_partner = "animechnik"

# =============================================================================
# СЦЕНА 17–18: ДАРЬЯ И РАЙДЕР («ГРАНИТ НАУКИ»)
# =============================================================================
label act3_darya_rider:
    $ ambient_mode = "autumn"
    $ location_name = "Университетский двор · день"
    play music bgm_daily_life fadeout 0.8 fadein 0.8
    scene bg university_exterior with fade_scene
    show vika neutral at pos_far_left
    show animechnik neutral at pos_mid_left

    "Неделя ещё не успела закончиться, а университет уже трещал по швам. Во дворе возле главного входа студенты сгрудились вокруг высокого парня в очках и строгом парадном пальто, который с абсолютно каменным лицом пытался припарковать... полупрозрачную каменную тень размером с внедорожник."
    show rider proud at enter_right(0.68)
    show darya annoyed at enter_right(0.86)
    d "Райдер, я просила — без зверя на публике! Скажи им, что это... арт-инсталляция кафедры дизайна!"
    show rider neutral at pos_mid_right, anim_nod
    rider "Приношу извинения, Дарья Уруковна. Но Гранит науки испытывает дискомфорт в тесных коридорах. Кроме того, в уставе кампуса нет запрета на выгул мифических аллегорий."
    show animechnik smile at pos_mid_left, anim_hop
    animechnik "О, гляди! Отличник-легенда собственной персоной! А я всё гадал, кто притащил сюда Гранит науки."
    show darya shocked at pos_far_right, anim_shake
    d "Вика?! Подожди... а этот в очках рядом с тобой — это же не твой старший брат?!"
    show vika neutral at pos_far_left
    v "Дарья, похоже, мы обе не до конца честно рассказывали, чем занимаемся после пар."
    show darya annoyed at pos_far_right
    d "Вот ещё! Я вообще-то не собиралась никому вредить — мне просто хотелось хоть раз доказать, что я способна выиграть что-то по-настоящему крупное. А Райдер... он вообще безобидный."
    show rider strict at pos_mid_right
    rider "Позвольте уточнить: в случае угрозы моему Мастеру я готов применить силу. Однако при прочих равных я предпочёл бы культурный диалог. В прошлые годы у меня, к сожалению, так и не появилось друзей среди одногруппников."
    show darya neutral at pos_far_right
    "Дарья смущённо отвела взгляд — и в ту же секунду каменный зверь Райдера фыркнул и рванул вперёд прямо через учебный двор!"
    show darya shocked at pos_far_right, anim_shake
    d "Райдер, тормози!! Вика, хватайся за упряжь — помоги его вырулить между лавочками, иначе нам обоим выговор!"
    call minigame_granit_runner
    play music bgm_daily_life fadeout 0.5 fadein 0.6
    scene bg university_exterior with dissolve_fast
    show vika smile at pos_far_left
    show animechnik smile at pos_mid_left
    show rider proud at pos_mid_right
    show darya neutral at pos_far_right
    if minigame_granit_won:
        d "Фух... Ладно, признаю — вырулила ты как профи! Даже ни одной урны не задели!"
    else:
        rider "Экстренное торможение выполнено успешно. Прошу прощения за повышенную турбулентность."

    menu:
        "Предложить Дарье и Райдеру временный союз против утечек времени":
            $ alliance_darya = True
            $ add_affinity("darya", 1)
            show vika smile at pos_far_left, anim_nod
            v "Дарья, нам всё равно придётся разбираться с временными сбоями. С аналитикой Райдера мы быстрее найдём источник."
            show rider proud at pos_mid_right, anim_nod
            rider "Благодарю за доверие, Виктория. Совместное исследование представляется мне крайне рациональным."
            show darya smirk at pos_far_right
            d "Ладно. Но после того как разберёмся с аномалиями — наш спор за первое место остаётся в силе!"
        "Оставить соперничество открытым":
            show vika neutral at pos_far_left
            v "Хорошо знать, кто на какой стороне. Будем надеяться, что нам не придётся сходиться всерьёз."
            show darya smirk at pos_far_right, anim_lean_in
            d "Не надейся, что я уступлю просто так, Вика."

    jump act3_lancer_council

# =============================================================================
# СЦЕНА 19–20: СТУДСОВЕТ, ЛАНСЕР И ДРУГ ДЕТСТВА (+ МИНИ-ИГРА 7 «ПРОЛОМ УСТАВА»)
# =============================================================================
label act3_lancer_council:
    $ ambient_mode = "sunlight"
    $ location_name = "Зал студсовета · вечер"
    play music bgm_mystery_wing fadeout 0.8 fadein 0.8
    play sound sfx_footsteps
    scene bg student_council with fade_scene
    show vika neutral at enter_left(0.20)
    show yudzi neutral at enter_left(0.36)

    "На следующее утро пропала целая группа студентов — точнее, они не могли выйти из крыла студсовета, пока «не сдадут все хвосты и не подпишут обновлённый кодекс поведения». Мы с Юдзи пришли проверить, что там творится."
    "В центре зала стояла девушка с угольно-чёрными волосами в безупречном белом мундире, опираясь на длинное серебристое копьё. А рядом с ней — человек, которого я меньше всего ожидала увидеть по ту сторону барьера."
    show lancer neutral at enter_right(0.68)
    show friend worried at enter_right(0.85)
    show vika surprised at pos_far_left, anim_hop
    v "Ты?! Подожди... ты тоже Мастер?! Почему ты ничего не сказал в библиотеке?!"
    show friend worried at pos_far_right
    f "Вика, выслушай... я не хотел втягивать тебя. Лансер просто хочет навести порядок — убрать поборы, несправедливые пересдачи, травлю..."
    show lancer stern at pos_mid_right, anim_lean_in
    play sound sfx_anomaly
    lancer "Порядок не спрашивает разрешения у хаоса. Копьё совета вводит правило зала: никто не покинет помещение, пока не признает приоритет общего блага над личными прихотями."
    "Двери за нашими спинами захлопнулись с глухим звоном. Друг детства шагнул ко мне — и внезапно остановился, словно уткнувшись в невидимую стену."
    show friend surprised at pos_far_right, anim_shake
    f "Лансер... ты заперла и меня тоже?!"
    show lancer neutral at pos_mid_right
    lancer "Закон един для всех, Мастер. Даже для того, кто его призвал. Так будет лучше для всех."
    show yudzi determined at pos_mid_left
    y "Вика, в лоб её копьё не пробить — в её зоне правила работают как физика. Но если поймать противоречие в её собственном уставе, барьер даст трещину."
    show vika determined at pos_far_left
    v "Значит, будем спорить по её же правилам!"

    call minigame_lancer_debate

    play music bgm_mystery_wing fadeout 0.4 fadein 0.6
    scene bg student_council with dissolve_fast
    show vika determined at pos_far_left
    show yudzi neutral at pos_mid_left
    show lancer sad at pos_mid_right
    show friend worried at pos_far_right

    if minigame_debate_won:
        play sound sfx_anomaly
        "Серебристое сияние вокруг дверей мигнуло и осыпалось искрами. Лансер на секунду опустила копьё — в её безупречной осанке впервые появилась трещина."
        lancer "Любопытно... вы утверждаете, что забота без права отказа перестаёт быть заботой. Мы вернёмся к этому спору, Виктория."
    else:
        f "Лансер, отмени барьер. Это приказ Мастера. Я не позволю запирать Вику."
        show lancer stern at pos_mid_right
        lancer "Хорошо. На этот раз я уступлю. Но беспорядок в этих стенах сам докажет мою правоту."

    show friend worried at pos_far_right
    f "Прости, Вика. Нам надо поговорить позже — когда всё это немного уляжется."
    hide lancer at exit_right
    hide friend at exit_right
    pause 0.40
    jump act3_archer_teacher

# =============================================================================
# СЦЕНА 21: АРЧЕР И ПРЕПОДАВАТЕЛЬНИЦА (ТРАВЛЯ И ВЫНУЖДЕННЫЙ КОНТРАКТ)
# =============================================================================
label act3_archer_teacher:
    $ ambient_mode = "sunlight"
    $ location_name = "Коридор корпуса · вечер"
    play sound sfx_chatter
    scene bg university_corridor with fade_scene
    show npc_girl_1 neutral at pos_far_left
    show archer mocking at pos_center, anim_lean_in
    show npc_guy_3 neutral at pos_far_right

    "Доказательство слов Лансер не заставило себя ждать. Через полчаса в главном коридоре парень в потёртой кожанке, лениво покручивая на пальце тяжёлый чёрный револьвер, зажал у стены двух первокурсников."
    archer "Да ладно, не тряситесь вы так. Я просто ностальгирую! В мои годы за то, что не поздоровались со старшим, сразу на пересдачу улетали — и никто пикнуть не смел."
    show vika determined at enter_left(0.22)
    v "Эй! Убери это немедленно и отойди от них!"
    show archer mocking at pos_center
    archer "Опа, свежая кровь! И метка на руке светится. Вот это подарок — давай проверим, насколько быстро ты бегаешь, Мастер?"
    "Красные лазерные точки вспыхнули по стенам коридора прямо между перепуганными первокурсниками — я метнулась сбивать его прицел сумкой и учебниками!"
    call minigame_archer_dodge
    play music bgm_battle fadeout 0.4 fadein 0.5
    scene bg university_corridor with dissolve_fast
    show vika determined at pos_left
    show archer mocking at pos_center
    show teacher_f angry at enter_right(0.74)
    teacher_f "Арчер! Не смей трогать студентов! Я приказываю тебе остановиться!"
    "Ребята из массовки, воспользовавшись паузой, мгновенно юркнули за угол. Я замерла: молодая доброжелательная преподавательница с соседней кафедры стояла прямо перед хулиганом, а её пальцы мелко дрожали."
    hide npc_girl_1 at exit_left
    hide npc_guy_3 at exit_right
    show archer annoyed at pos_center
    archer "Опять ты портишь всё веселье... Надо же, тихоня с третьего ряда теперь читает лекции. Помнишь, как ты прятала конспекты, когда я входил в аудиторию? Смешно, что тубус привязал меня именно к тебе."
    show teacher_f afraid at pos_right, anim_shake
    show teacher_f angry at pos_right
    teacher_f "Прошло десять лет. Ты больше не можешь запугивать людей безнаказанно — пока контракт на мне, ты не тронешь ни одного студента."
    show archer mocking at pos_center
    archer "Ну-ну. Посмотрим, надолго ли хватит твоей храбрости, когда я доберусь до тубуса и верну себе лучшие годы. Увидимся, первокурсница."
    hide archer at exit_right
    show teacher_f sad at pos_right
    teacher_f "Прости, что тебе пришлось это видеть... Будь осторожна, он не остановится."
    hide teacher_f at exit_right
    pause 0.35
    jump act3_pre_raid

# =============================================================================
# СЦЕНА 24–25: НОЧЬ ПЕРЕД ШТУРМОМ БАЗЫ UNKNOWN (+ 3-Я СМЕНА ОДЕЖДЫ И ВЫБОР ДОВЕРИЯ)
# =============================================================================
label act3_pre_raid:
    $ ambient_mode = "autumn"
    $ location_name = "Ладожская улица · закат перед штурмом"
    play music bgm_campus_morning fadeout 0.8 fadein 0.8
    scene bg ladozhskaya_street with fade_scene
    "К концу недели время в кампусе окончательно сошло с ума: в третьей аудитории дважды подряд шёл вторник, а у всей группы на час пропали зачёты из электронного деканата — студенты списали всё на очередное обновление портала."
    "Ассассин вместе с Райдером вычислили источник: внешняя база за окраиной кампуса, где прячутся Кастер по прозвищу Unknown и его Мастер — студент Сергей. Вылазку назначили на полночь."
    "Перед выходом в город я на минуту остановилась у зеркала — хотелось хотя бы самой решать, как я выгляжу в этот сумасшедший вечер."
    call choose_vika_outfit

    show vika neutral at pos_left
    "На осенней Ладожской улице зажигались фонари. До штурма оставался час — и я поняла, что мне нужно поговорить хоть с кем-то одним, без чужих ушей, и доверить ему собранные заметки."
    menu:
        "Поговорить с Анимечником":
            $ pre_raid_partner = "animechnik"
            $ add_affinity("animechnik", 2)
            play music bgm_romance fadeout 0.8 fadein 0.8
            show animechnik neutral at enter_right(0.72)
            if vika_outfit == "festive":
                show animechnik smile at pos_right
                animechnik "Серьёзно, в этом наряде ты выглядишь так, будто мы идём на свидание, а не штурмовать логово прогульщика."
            elif vika_outfit == "street":
                show animechnik smile at pos_right
                animechnik "Отличный выбор для прогулки по Ладожской. Мне этот район как родной."
            animechnik "Если там станет жарко — держись за мной. Я не дам никому сломать тебе первый семестр, Вик."
            show vika smile at pos_left
            v "Только сам под удар не лезь, ладно? Мне нужен живой напарник, а не красивая легенда."
        "Поговорить с Юдзи":
            $ pre_raid_partner = "yuji"
            $ add_affinity("yuji", 2)
            play music bgm_romance fadeout 0.8 fadein 0.8
            show yudzi neutral at enter_right(0.72)
            if vika_outfit != "casual":
                show yudzi smile at pos_right
                y "Ты... переоделась. Тебе идёт."
            y "Спасибо, что доверила мне эти записи. Раньше я всегда отступал, когда начинались проблемы. Но сегодня я не уйду в сторону."
            show vika smile at pos_left
            v "Тогда прикрываем друг друга. Без секретов?"
            show yudzi smile at pos_right, anim_nod
            y "Без секретов."
        "Поговорить с Другом детства":
            $ pre_raid_partner = "friend"
            $ add_affinity("friend", 2)
            play music bgm_romance fadeout 0.8 fadein 0.8
            show friend neutral at enter_right(0.72)
            if vika_outfit != "casual":
                show friend smile at pos_right
                f "Красивый образ. Сразу вспомнил, как мы в школе перед праздниками спорили, кто дольше собирается."
            f "Я знаю, что с Лансер всё стало сложно. Но я пришёл на штурм не ради её устава, а чтобы ты не осталась там одна."
            show vika smile at pos_left
            v "Спасибо. Мне правда было важно это услышать."

    jump act3_raid_unknown

# =============================================================================
# СЦЕНА 26–29: ШТУРМ БАЗЫ СЕРГЕЯ И UNKNOWN (+ МИНИ-ИГРА 8 «ВРЕМЕННАЯ МАТРИЦА»)
# =============================================================================
label act3_raid_unknown:
    $ ambient_mode = "mystery"
    $ location_name = "Подземная база Unknown · полночь"
    play music bgm_battle fadeout 0.6 fadein 0.8
    play sound sfx_footsteps
    scene bg holy_tubus_hall with fade_scene
    show vika determined at pos_far_left
    show animechnik neutral at pos_mid_left
    show unknown smirk at enter_right(0.68)
    show sergey afraid at enter_right(0.86)

    "Старинный сводчатый зал под бывшим техническим складом гудел от фиолетовых разрядов. В центре парили многогранные кубики D20, отмеряя чужие, перепутанные минуты."
    unknown_char "Какая честь! Почти вся шестая война пожаловала на факультатив без записи. Бросаем на инициативу, господа?"
    show animechnik smile at pos_mid_left
    animechnik "Подожди... это ты тот самый легендарный прогульщик Unknown? Ты реально сдвигал время, чтобы не ходить на пары по матану, и облысел от перегрузки?!"
    show unknown angry at pos_mid_right, anim_shake
    unknown_char "Не смей издеваться! Ты хоть представляешь, каково это — пропустить четыре года, отшучиваясь «успею потом», а потом проснуться и понять, что у тебя пустая зачётка и пустая жизнь?!"
    "В его голосе под капюшоном вдруг не осталось ни грамма театральности — только горькая, до боли знакомая студенческая паника."
    show sergey neutral at pos_far_right
    sergey "Хватит! Я вообще не ради победы эту установку собрал! Посмотрите на логи — в 2013-м, 2021-м и 2029-м реальность уже трижды переписывали! Я просто хотел выяснить, какая версия мира была настоящей!"
    show assassin surprised at pos_center with dissolve_fast
    assassin "Подожди... у тебя в базе сохранился протокол Первой войны 2013 года?! И имя победителя?!"
    play sound sfx_anomaly
    scene bg holy_tubus_hall with vpunch
    show vika surprised at pos_far_left
    show unknown surprised at pos_mid_right
    show sergey afraid at pos_far_right
    sergey "Чёрт! Контур пошёл в разнос! Если матрица рванёт, весь квартал отбросит на десять лет назад!"
    show vika determined at pos_far_left, anim_hop
    v "Сергей, отойди от пульта — я попробую выровнять узлы вручную!"

    call minigame_unknown_matrix

    scene bg holy_tubus_hall with flash_anomaly
    show vika worried at pos_far_left
    show animechnik neutral at pos_mid_left
    show unknown serious at pos_mid_right
    show sergey neutral at pos_far_right

    "Фиолетовые дуги погасли, и парящие кубики со стуком рассыпались по каменному полу. Unknown медленно опустил руки — силы Кастера были на исходе."
    unknown_char "Что ж... похоже, моя пересдача снова отменяется. Забирайте архив, пока я не исчез."
    hide unknown with dissolve_slow
    show sergey afraid at pos_right
    sergey "Установка отключена, но сервер с расшифровками 2013 года ещё жив. Если сохранишь диск — сможешь узнать, кто создал тубус и как остановить цикл. Но пока он цел, им может воспользоваться кто угодно."

    menu:
        "Сохранить архив Сергея ради расследования Первой войны":
            $ saved_sergei_data = True
            $ add_mystery(2)
            show vika determined at pos_far_left, anim_nod
            v "Я забираю данные. Если мы просто закроем глаза, через четыре года здесь окажутся следующие первокурсники."
            show sergey smirk at pos_right
            sergey "Разумный выбор. Если понадобится расшифровка — я на связи."
        "Уничтожить оборудование ради безопасности студентов":
            $ saved_sergei_data = False
            show vika determined at pos_far_left
            v "Слишком опасно. Анимечник — руби сервер, пока аномалия не разгорелась снова."
            play sound sfx_door_thud
            show animechnik neutral at pos_mid_left, anim_lean_in
            "Одним точным ударом клинка серверная стойка рассыпалась снопом искр. Сергей только устало выдохнул."

    jump act3_crossroads

# =============================================================================
# СЦЕНА 30: ТРИ ДОРОГИ К ТУБУСУ (РАЗВИЛКА НА РУТЫ И ИСТИННЫЙ ФИНАЛ)
# =============================================================================
label act3_crossroads:
    $ ambient_mode = "autumn"
    $ location_name = "Кампус · развилка перед финалом"
    play music bgm_campus_morning fadeout 0.8 fadein 0.8
    scene bg university_exterior with fade_scene
    show vika neutral at pos_center

    "После штурма хрупкое перемирие рассыпалось. До активации Святого тубуса в зале под старым крылом оставались считанные дни — и каждый из нас должен был решить, за кого и ради чего он идёт до конца."
    "Я перебирала в голове всё, что произошло за эту сумасшедшую осень, и понимала: пора выбрать свой путь."

    menu:
        "Идти до конца рядом с Анимечником — «Оставить прошлое»":
            jump route_animechnik
        "Встать плечом к плечу с Юдзи — «Сделать шаг сейчас»":
            jump route_yuji
        "Остановить Лансер вместе с Другом детства — «Рай по приказу»":
            jump route_friend
        "Раскрыть тайну создателя 2013 года и сломать цикл (Мистический путь)" if saved_sergei_data and mystery_points >= 4:
            jump route_true_mystery
        "Отказаться от борьбы за тубус и выбрать спокойную жизнь (Нейтральный путь)":
            jump ending_neutral_ordinary
