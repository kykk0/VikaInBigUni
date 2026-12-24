# АКТ IV: Три романтических рута, два нейтральных финала и Истинный мистический финал

default spared_kalina = False

# =============================================================================
# РУТ А — АНИМЕЧНИК / СЕЙБЕР: «ОСТАВИТЬ ПРОШЛОЕ»
# =============================================================================
label route_animechnik:
    $ ambient_mode = "autumn"
    $ location_name = "Ладожская улица · закат"
    play music bgm_romance fadeout 0.8 fadein 1.0
    $ unlock_cg("cg_route_animechnik")
    scene cg route_animechnik with fade_scene

    "Мы шли по Ладожской улице без мечей, без заклинаний и без дурацкого пафоса. Осенний ветер гонял по плитке жёлтые листья, а Анимечник — впервые за всё время — шёл медленно, засунув руки в карманы."
    animechnik "Вот здесь, за углом, раньше была кофейня. Мы туда забегали после зачётов. Когда она подала заявление на академ, я решил, что она просто сбежала от меня — и полгода строил из себя самого громкого парня на потоке, чтобы никто не заметил, как мне паршиво."
    v "А ты хоть раз спросил, почему она ушла в академ?"
    animechnik "...Нет. Я тогда был слишком занят тем, чтобы обижаться красиво."
    "Он остановился под фонарём и посмотрел на меня поверх синих стёкол."
    animechnik "Знаешь, что самое смешное? Я пришёл в эту войну, чтобы вернуться в тот вечер и всё переиграть. А сейчас смотрю на тебя — и ловлю себя на том, что вообще не хочу ничего переписывать. Потому что тогда мы с тобой никогда бы не встретились в той пыльной аудитории."
    v "Звучит опасно близко к признанию, Сейбер."
    animechnik "Это оно и есть, Вик. Просто без меча в руке я немного нервничаю."

    # Реванш с Калиной на стадионе
    $ ambient_mode = "mystery"
    $ location_name = "Стадион · реванш"
    play music bgm_battle fadeout 0.6 fadein 0.8
    scene bg stadium with fade_scene
    show vika determined at pos_far_left
    show animechnik neutral at pos_mid_left
    show kalina smirk at enter_right(0.66)
    show teacher strict at enter_right(0.86)

    teacher "Вы всё-таки дошли до финала. Берсерк, на этот раз без пощады."
    show kalina rage at pos_mid_right, anim_lean_in
    kalina "Опять ты, Сейбер! Ну давай посмотрим, выучил ли ты мой темп!"

    if kalina_empathy:
        show vika determined at pos_far_left, anim_hop
        v "Калина, стой! Я читала архив про твою курсовую! Твой Мастер вообще не собирается отдавать тебе желание — он использует тебя ради своей ошибки двадцатилетней давности!"
        show kalina shocked at pos_mid_right, anim_shake
        kalina "Что?! Профессор... это правда? Вы обещали, что я смогу поменять научрука!"
        show teacher strict at pos_far_right
        teacher "Детская прихоть не стоит изменения истории, Берсерк. Выполняй приказ."
        show kalina despair at pos_mid_right
        "Огонь вокруг бутс Калины медленно погас. Он перекинул мяч из руки в руку и устало усмехнулся."
        kalina "Знаете что? Я уже один раз позволил преподавателю сломать мне любовь к футболу. Второй раз не выйдет. Я выхожу из матча."
        menu:
            "Отпустить Калину с миром":
                $ spared_kalina = True
                $ add_affinity("animechnik", 1)
                show animechnik smile at pos_mid_left, anim_nod
                animechnik "Уважаю, спортсмен. Если когда-нибудь вернёшься на поле — позови на трибуны."
                show kalina smirk at pos_mid_right
                kalina "Договорились, очкарик. Удачи вам."
                hide kalina at exit_right
                hide teacher at exit_right
            "Довести бой до конца":
                call minigame_kalina_duel(rounds=4)
                hide kalina with dissolve_fast
                hide teacher at exit_right
    else:
        call minigame_kalina_duel(rounds=4)
        "Анимечник наконец просчитал углы разгона Берсерка и выбил мяч точным контрударом. Калина опустился на колено, признавая поражение, и преподаватель отступил в тень."
        hide kalina with dissolve_fast
        hide teacher at exit_right

    # Кульминация у Святого тубуса
    $ location_name = "Зал Святого тубуса · финал"
    play music bgm_mystery_wing fadeout 0.8 fadein 0.8
    scene bg holy_tubus_hall with fade_scene
    show vika worried at pos_left
    show animechnik neutral at pos_right

    "Перед нами на каменном постаменте лежал обычный с виду чертёжный тубус — только от его крышки тянулось холодное белое сияние. Война подошла к концу. И вместе с ней вступило в силу главное правило: все призванные Слуги исчезают."
    show animechnik sad at pos_mid_right
    animechnik "Ну вот и всё, Мастер. Я свой выбор сделал — прошлое остаётся в прошлом. Так что... пора прощаться."
    show vika determined at pos_left, anim_hop
    v "Нет! Подожди! В записях 2013 года Ассассин и Сергей нашли лазейку: проклятый меч Ладожской улицы хранит отпечаток твоей личности независимо от контракта! Если мы синхронизируем печати сейчас, когда Слуга исчезнет, ты сможешь вернуться обычным человеком!"

    if saved_sergei_data and (affinity_animechnik >= 3 or saber_opened_up):
        show animechnik surprised at pos_mid_right
        animechnik "Ты серьёзно всё это время искала способ вытащить меня обратно?!"
        v "Ты же обещал не лезть под удар и дожить до весны. Не двигайся — я сниму печать 2013 года!"
        call minigame_tubus_cipher
        if minigame_cipher_won or saved_sergei_data:
            jump ending_romance_animechnik
        else:
            jump ending_neutral_after_storm
    else:
        show vika worried at pos_left
        "Без сохранённого архива Сергея я не знала, как закрепить отпечаток в клинке. Анимечник мягко коснулся моего плеча и улыбнулся — уже без бравады."
        show animechnik smile at pos_mid_right
        animechnik "Не вини себя, Вик. Одного этого семестра мне хватило на десять жизней вперёд. Береги себя."
        hide animechnik with dissolve_slow
        "Когда золотые искры растворились под сводами зала, на камне остался только тихий, остывший меч. Я закрыла тубус и ушла, не загадав ни одного желания."
        jump ending_neutral_after_storm

label ending_romance_animechnik:
    play music bgm_romance fadeout 0.8 fadein 1.0
    scene bg holy_tubus_hall with flash_anomaly
    show vika worried at pos_left
    show animechnik smile at pos_mid_right
    "Закон войны не отменить: по краям его фигуры уже рассыпались синие искры. Он отдал мне меч — клинок тихо вспыхнул, вбирая в себя тёплый отблеск, и погас."
    animechnik "Если всё сработает — я приду уже без магии и без понтов. Дождись меня, ладно?"
    hide animechnik with dissolve_slow
    "В зале стало пусто. Война закончилась."

    $ ambient_mode = "autumn"
    $ location_name = "Университетский двор · весна 2034"
    scene bg university_exterior with dissolve_slow
    show vika smile at pos_left
    "Прошло три месяца. Я уже почти перестала носить с собой старый конспект и свыклась с тихими коридорами — пока однажды на выходе из главного корпуса кто-то не окликнул меня знакомым наглым голосом."
    show animechnik smile at enter_right(0.72)
    animechnik "Простите, девушка, вы случайно не подскажете, где тут ближайшая столовая? Говорят, сосиски в тесте тут легендарные."
    "На нём не было ни меча, ни магического сияния — только потрёпанный рюкзак и те самые круглые синие очки."
    show vika smile at pos_mid_left, anim_hop
    v "Ты опоздал на целый семестр, идиот."
    show animechnik smile at pos_mid_right
    animechnik "Зато теперь у меня куча свободного времени, чтобы всё наверстать. Пойдём пить кофе, Вика?"

    $ unlock_ending("end_rom_animechnik")
    $ ambient_mode = "none"
    hide screen location_label
    stop music fadeout 2.0
    scene expression Solid("#0c111a") with dissolve_slow
    centered "{size=48}Романтический финал 1: Меч Ладожской улицы{/size}\n\n{size=30}Открыт в Галерее!{/size}"
    return

# =============================================================================
# РУТ Б — ЮДЗИ БАЛАБАНОВ: «СДЕЛАТЬ ШАГ СЕЙЧАС»
# =============================================================================
label route_yuji:
    $ ambient_mode = "sunlight"
    $ location_name = "Аудитория · вечер перед финалом"
    play music bgm_romance fadeout 0.8 fadein 1.0
    $ unlock_cg("cg_route_yuji")
    scene cg route_yuji with fade_scene

    "После штурма аудитория на третьем этаже стала нашим единственным тихим местом. За окнами садилось солнце, а Юдзи молча протянул мне один наушник от своего плеера."
    v "Знаешь, ты впервые за весь семестр не делаешь вид, что я тебе мешаю."
    y "Ты мне никогда не мешала. Я просто... плохо умею говорить вовремя."
    "Он опустил взгляд на стол, сжимая провод наушников."
    y "Два года назад моего единственного близкого друга травили в школе прямо у меня на глазах. А я просто надел наушники и прошёл мимо, сделав вид, что не слышу. Вот ради этого одного вечера я и ввязался в войну за тубус."
    v "Юдзи... но даже если ты сотрёшь тот день, ты же всё равно будешь помнить, почему потянулся к тубусу. Разве не важнее то, что ты делаешь сейчас?"
    y "...Поэтому я и боялся, что ты окажешься права."

    scene bg university_corridor with fade_scene
    show vika neutral at pos_far_left
    show yudzi neutral at pos_mid_left
    show assassin sad at pos_mid_right
    "В коридоре нас догнала Ассассин — на этот раз без привычной беготни и шуток."
    assassin "Ребят... я должна признаться. Я хотела выиграть реванш не ради мести. Мне просто было невыносимо стыдно, что наш кружок в 2013-м сломал столько судеб. Но теперь я понимаю: победа ничего не исправит. Надо сжечь оригинальные чертежи тубуса."
    show yudzi determined at pos_mid_left
    y "Арчер уже глушит связь в старом крыле. Вика, помоги пробить его защиту с ноутбука, пока он не перекрыл выход!"
    call minigame_yuji_hack

    # Столкновение с Арчером и Преподавательницей
    $ ambient_mode = "mystery"
    $ location_name = "Старое крыло · решающий шаг"
    play music bgm_battle fadeout 0.6 fadein 0.8
    scene bg old_wing with fade_scene
    show vika surprised at pos_far_left
    show yudzi determined at pos_mid_left
    show archer mocking at enter_right(0.68)
    show teacher_f angry at enter_right(0.86)

    archer "О, гляньте-ка, тихоня в наушниках и девчонка из первого ряда! Выход закрыт — отдавайте пропуск к тубусу, пока я добрый!"
    "Арчер вскинул чёрный револьвер прямо в мою сторону. Я не успела отшатнуться — потому что Юдзи, ни секунды не колеблясь, шагнул передо мной, закрывая меня собой."
    show yudzi determined at step_closer(0.45)
    y "В этот раз я мимо не пройду."
    show assassin angry at enter_left(0.28)
    assassin "А я с тобой, Мастер! Погнали!"
    show teacher_f angry at pos_far_right, anim_hop
    teacher_f "Арчер, хватит! Я запрещаю тебе стрелять — командным заклинанием я разрываю наш контракт прямо сейчас!"
    play sound sfx_anomaly
    show archer shocked at pos_mid_right, anim_shake
    archer "Ты... ты спятила?! Без контракта я же исчезну!"
    teacher_f "И это лучшее, что может случиться с этим университетом. Прощай."
    hide archer with dissolve_slow
    "Револьвер рассыпался чёрным пеплом. Преподавательница устало прислонилась к стене — впервые за долгие годы на её лице не было страха."

    if affinity_yuji >= 3 or yuji_trust:
        jump ending_romance_yuji
    else:
        jump ending_neutral_ordinary

label ending_romance_yuji:
    $ ambient_mode = "autumn"
    $ location_name = "Университетский двор · тихое утро"
    play music bgm_romance fadeout 0.8 fadein 1.0
    scene bg holy_tubus_hall with fade_scene
    show vika smile at pos_left
    show yudzi smile at pos_mid_right
    show assassin playful at pos_far_right
    "В зале тубуса Юдзи положил руку на артефакт — и спокойно отодвинул его в сторону, отказавшись переписывать прошлое."
    y "Я не хочу стирать свою ошибку. Я хочу, чтобы дальше мне не было за себя стыдно."
    assassin "Вот это мой Мастер! Записи 2013-го я сожгла — больше таких игрушек никто не соберёт. Не обижай Вику, цундере!"
    hide assassin with dissolve_slow

    scene bg university_exterior with dissolve_slow
    show vika smile at pos_mid_left
    show yudzi smile at pos_mid_right
    "Когда мы вышли во двор, солнце уже поднялось над главным корпусом. Юдзи снял наушники, убрал их в рюкзак и неловко, но уверенно взял меня за руку."
    y "Пойдём на первую пару. И... после неё можем зайти в столовую. Вдвоём."
    v "Пойдём, Юдзи."

    $ unlock_ending("end_rom_yuji")
    $ ambient_mode = "none"
    hide screen location_label
    stop music fadeout 2.0
    scene expression Solid("#0c111a") with dissolve_slow
    centered "{size=48}Романтический финал 2: Тишина вдвоём{/size}\n\n{size=30}Открыт в Галерее!{/size}"
    return

# =============================================================================
# РУТ В — ДРУГ ДЕТСТВА И ЛАНСЕР: «РАЙ ПО ПРИКАЗУ»
# =============================================================================
label route_friend:
    $ ambient_mode = "autumn"
    $ location_name = "Университетский двор · разговор начистоту"
    play music bgm_romance fadeout 0.8 fadein 1.0
    $ unlock_cg("cg_route_friend")
    scene cg route_friend with fade_scene

    "Под золотыми клёнами во дворе мы впервые за всю войну говорили так же просто, как раньше — и в то же время совсем по-взрослому."
    f "Знаешь, почему я вообще согласился слушать Лансер? Я видел, как из-за таких, как Арчер, люди ломаются и бросают учёбу. Мне казалось, что если навести идеальный порядок, я смогу защитить и тебя."
    v "Но если ради безопасности никому нельзя сказать «нет» — это уже не защита, а клетка. Даже ты сам в ней застрял."
    f "...Да. И я больше не хочу прятаться за её копьём."

    $ ambient_mode = "mystery"
    $ location_name = "Зал студсовета · решающий спор"
    play music bgm_battle fadeout 0.6 fadein 0.8
    scene bg student_council with fade_scene
    show vika determined at pos_far_left
    show friend determined at pos_mid_left
    show lancer angry at pos_right, anim_lean_in

    "Когда мы вошли в зал студсовета, воздух звенел от серебристой магии. Лансер развернула барьер на весь корпус, требуя немедленной передачи Святого тубуса."
    lancer "Мастер! Вы сами видели Арчера! Пока студентам оставляют право нарушать правила, слабые будут страдать. Подчинитесь уставу!"
    show friend determined at step_closer(0.45)
    f "Нет, Лансер. Ты сама когда-то боролась за студентов, потому что верила в них. А сейчас ты отбираешь у них право даже ошибиться."
    show vika determined at pos_far_left
    v "Мы остановим таких, как Арчер, сами — без магической диктатуры. Слышишь? Твоя цель была благородной, но твой метод убивает её саму."
    "Серебристый барьер загудел и пошёл пульсирующими волнами — нужно пробить его резонанс прямо в такт!"
    call minigame_barrier_rhythm
    play music bgm_battle fadeout 0.4 fadein 0.5
    scene bg student_council with dissolve_fast
    show vika determined at pos_far_left
    show friend determined at pos_mid_left
    show lancer sad at pos_right
    "Копьё совета дрогнуло. Серебристая стена вокруг дверей рассыпалась мягким светом."
    lancer "Значит... я и правда стала тем самым ректоратом, против которого когда-то восстала. Прости меня, Мастер. Докажите мне, что люди справляются без приказа."
    hide lancer with dissolve_slow

    "Перед тем как исчезнуть, она оставила на столе студсовета старую ведомость 2013 года — и почерк на подписи первого победителя до жути напоминал заметки нашего строгого преподавателя..."
    $ add_mystery(2)

    if affinity_friend >= 3 or childhood_bond:
        jump ending_romance_friend
    else:
        jump ending_neutral_after_storm

label ending_romance_friend:
    $ ambient_mode = "autumn"
    $ location_name = "Университетский двор · новое начало"
    play music bgm_romance fadeout 0.8 fadein 1.0
    scene bg university_exterior with dissolve_slow
    show vika smile at pos_mid_left
    show friend smile at pos_mid_right
    "В зале тубуса мы закрыли артефакт, не переписав ни одной строчки истории. Идеального рая по приказу не случилось — зато университет остался живым и настоящим."
    f "Забавно: мы приехали сюда как старые знакомые из детства, а в итоге узнали друг друга заново."
    v "И на этот раз без секретов между факультетами?"
    show friend smile at pos_mid_right, anim_nod
    f "Ни одного. Пойдём в библиотеку — у нас всё ещё висит та самая курсовая."

    $ unlock_ending("end_rom_friend")
    $ ambient_mode = "none"
    hide screen location_label
    stop music fadeout 2.0
    scene expression Solid("#0c111a") with dissolve_slow
    centered "{size=48}Романтический финал 3: Взрослый выбор{/size}\n\n{size=30}Открыт в Галерее!{/size}"
    return

# =============================================================================
# ИСТИННЫЙ / МИСТИЧЕСКИЙ ФИНАЛ: «ШЕСТАЯ ВОЙНА · СОЗДАТЕЛЬ 2013 ГОДА»
# =============================================================================
label route_true_mystery:
    $ ambient_mode = "mystery"
    $ location_name = "Зал Святого тубуса · правда 2013 года"
    play music bgm_mystery_wing fadeout 0.8 fadein 1.0
    scene bg holy_tubus_hall with fade_scene
    show vika determined at pos_far_left
    show assassin surprised at pos_mid_left
    show teacher neutral at pos_mid_right
    show kalina neutral at pos_far_right

    "Сопоставив архив Сергея, фотографию 2013 года и старые ведомости, мы привели в зал Святого тубуса всех, кто согласился выслушать правду — Юдзи с Ассассином, Дарью с Райдером, Друга детства и Анимечника."
    "Но у постамента нас уже ждал один человек. Наш строгий преподаватель стоял перед тубусом без обычной непроницаемой маски."
    show assassin sad at pos_mid_left, anim_shake
    assassin "...Нет. Не может быть. Очки, почерк, даже привычка складывать конспекты... Это был ты. Ты выиграл Первую войну в 2013-м."
    show teacher strict at pos_mid_right
    teacher "Я надеялся, что ты меня не узнаешь. В 2013 году наш кружок должен был закрыться после отчисления одного из соавторов. Я выиграл первую войну и переписал один-единственный протокол экзамена, чтобы спасти товарища."
    show teacher neutral at pos_mid_right
    teacher "Я не знал, что эффект бабочки закрепит наш эксперимент в фундаменте университета — и каждые четыре года студенты снова будут призывать легенды и ломать себе жизни. Двадцать лет я оставался здесь преподавать, чтобы в 2033-м выиграть снова и закрыть цикл навсегда."
    show kalina shocked at pos_far_right, anim_shake
    kalina "Погоди, профессор... ты двадцать лет тащил этот груз один и даже мне не сказал? А я думал, тебе просто плевать на мою курсовую..."
    show kalina smirk at pos_far_right
    kalina "Ладно, дед. Хоть раз в жизни ты объяснил задачу по-человечески. Но переписывать 2013-й снова — это же ещё одна бабочка. Давайте просто разберём эту штуку до винтика!"
    show vika determined at pos_far_left, anim_hop
    v "Он прав! У нас есть ключи Сергея и протокол Ассассина. Мы можем не загадывать желание, а деактивировать печати Святого тубуса навсегда!"

    call minigame_tubus_cipher

    play music bgm_romance fadeout 0.8 fadein 1.2
    $ unlock_cg("cg_true_ending")
    scene cg true_ending with flash_anomaly

    "Четыре печати одна за другой погасли с чистым хрустальным звоном. Белое сияние над тубусом поднялось к каменным сводам и рассыпалось мягким золотым дождём — впервые за двадцать лет цикл был сломан."
    "В зале одновременно появились Слуги — больше не враги, а просто легенды, которым наконец позволили уйти с миром."
    animechnik "Ну что, первокурсница — переиграла всю шестую войну на одном упрямстве. Горжусь тобой."
    assassin "Прощай, 2013-й! Больше никаких войн в 2037-м — живите спокойно, народ!"
    teacher "Спасибо, Виктория. Вы оказались мудрее всех нас двадцать лет назад."

    $ ambient_mode = "autumn"
    $ location_name = "Бауманка · обычное осеннее утро"
    scene bg university_exterior with dissolve_slow
    show vika smile at pos_far_left
    show yudzi smile at pos_mid_left
    show darya smirk at pos_mid_right
    show friend smile at pos_far_right
    "На следующее утро Святой тубус превратился в самый обычный пластиковый тубус для чертежей. В расписании больше не было пропавших аудиторий, а впереди нас ждала обычная, живая студенческая осень — которую мы выбрали сами."

    $ unlock_ending("end_true_mystery")
    $ ambient_mode = "none"
    hide screen location_label
    stop music fadeout 2.0
    scene expression Solid("#0c111a") with dissolve_slow
    centered "{size=48}Истинный мистический финал: Конец цикла 2013–2033{/size}\n\n{size=30}Тайна Святого тубуса раскрыта! Финал открыт в Галерее.{/size}"
    return

# =============================================================================
# НЕЙТРАЛЬНЫЕ ФИНАЛЫ (2 ШТУКИ ПО ТЗ)
# =============================================================================
label ending_neutral_ordinary:
    $ ambient_mode = "autumn"
    $ location_name = "Кампус · обычный семестр"
    play music bgm_campus_morning fadeout 0.8 fadein 1.0
    scene bg university_exterior with fade_scene
    show vika neutral at pos_center
    "Я решила не вмешиваться в финальную схватку за Святой тубус. В конце концов, я приехала сюда учиться, а не перекраивать время."
    "Через неделю странные сбои в расписании исчезли сами собой — кто-то завершил войну без изменения истории, и призванные легенды тихо растаяли в осеннем тумане."
    "Впереди были зачёты, столовая и обычные студенческие будни — спокойные, понятные и совсем не магические."

    $ unlock_ending("end_neutral_1")
    $ ambient_mode = "none"
    hide screen location_label
    stop music fadeout 1.8
    scene expression Solid("#0c111a") with dissolve_slow
    centered "{size=48}Нейтральный финал 1: Обычный семестр{/size}\n\n{size=30}Открыт в Галерее!{/size}"
    return

label ending_neutral_after_storm:
    $ ambient_mode = "sunlight"
    $ location_name = "Учебный корпус · после бури"
    play music bgm_campus_morning fadeout 0.8 fadein 1.0
    scene bg university_corridor with fade_scene
    show vika neutral at pos_center
    "Война закончилась без победителя, изменившего прошлое. Слуги исчезли, оставив после себя лишь несколько странных воспоминаний и тишину в старом крыле."
    "Я прошла по солнечному коридору на очередную пару, зная, что никогда не забуду эту осень — но всё-таки рада, что жизнь вернулась в своё русло."

    $ unlock_ending("end_neutral_2")
    $ ambient_mode = "none"
    hide screen location_label
    stop music fadeout 1.8
    scene expression Solid("#0c111a") with dissolve_slow
    centered "{size=48}Нейтральный финал 2: После бури{/size}\n\n{size=30}Открыт в Галерее!{/size}"
    return
