# Экран «Главы» — быстрый переход к любому акту, мини-игре или финальной ветке
# Доступен из главного меню и из меню паузы. При прыжке выставляются корректные флаги и счётчики.

init python:
    CHAPTER_TABS = [
        ("act1", "Акт I"),
        ("act2", "Акт II"),
        ("act3", "Акт III"),
        ("act4", "Акт IV · Финалы"),
    ]

    CHAPTERS_BY_TAB = {
        "act1": [
            ("АКТ I", "Глава 1 · Поступление и Навигатор", "Первый день в Бауманке, выбор наряда и схема корпусов.", "chap_01", "#38bdf8"),
            ("АКТ I", "Глава 2 · Юдзи, Дарья и Кофе-раш", "Практикум, мемори с Дарьей, друг детства и «Кофе-раш».", "chap_02", "#38bdf8"),
            ("АКТ I", "Глава 3 · Библиотека и Старое крыло", "Читальный зал, сбой времени на часах и порог призыва.", "chap_03", "#38bdf8"),
        ],
        "act2": [
            ("АКТ II", "Глава 4 · Призыв Сейбера", "Мега-кликер призыва, Анимечник и правила Святого тубуса.", "chap_04", "#facc15"),
            ("АКТ II", "Глава 5 · Бой на стадионе с Калиной", "Ночной матч «Огненный пенальти» и тайна курсовой.", "chap_05", "#facc15"),
            ("АКТ II", "Глава 6 · Юдзи и Ассассин (фото 2013)", "Тест на реакцию «Не моргай» и правда о создании тубуса.", "chap_06", "#facc15"),
        ],
        "act3": [
            ("АКТ III", "Глава 7 · Дарья и «Турбо-Гранит»", "3-полосный раннер по кампусу и разговор с Райдером.", "chap_07", "#c084fc"),
            ("АКТ III", "Глава 8 · Студсовет, Лансер и Арчер", "«Пролом устава» и «Снайпер-детектор» в коридоре.", "chap_08", "#c084fc"),
            ("АКТ III", "Глава 9 · Ладожская и Штурм Unknown", "Вечерний выбор наряда, база Сергея и «Временная матрица».", "chap_09", "#c084fc"),
        ],
        "act4": [
            ("ВЫБОР", "Развилка · Выбор любого рута", "Открыты все 4 ветки (включая Истинный мистический путь) и нейтрал.", "chap_10", "#4ade80"),
            ("РУТ А", "Рут А · Анимечник", "Реванш с Калиной, ритуал меча и романтический финал 1.", "chap_11", "#60a5fa"),
            ("РУТ Б", "Рут Б · Юдзи Балабанов", "«Хакер-спидран», бой с Арчером и романтический финал 2.", "chap_12", "#60a5fa"),
            ("РУТ В", "Рут В · Друг детства и Лансер", "«Ритм-прорыв» барьера и романтический финал 3.", "chap_13", "#60a5fa"),
            ("ФИНАЛ", "Истинный мистический финал (2013–2033)", "Личность победителя 2013 года, «Протокол 2013» и 7-я CG.", "chap_14", "#f472b6"),
        ],
    }

    def _prepare_chapter_state(preset):
        store.current_speaker = None
        store.ambient_mode = "none"
        store.vika_outfit = "casual"
        if preset in ("act2", "act3", "act4"):
            store.helped_student = True
            store.yuji_trust = True
            store.childhood_bond = True
            store.campus_curiosity = True
            store.found_club_emblem = True
            store.affinity_yuji = 2
            store.affinity_friend = 2
            store.affinity_darya = 1
            store.mystery_points = 2
        if preset in ("act3", "act4"):
            store.kalina_empathy = True
            store.saber_opened_up = True
            store.affinity_animechnik = 3
            store.affinity_yuji = 3
            store.affinity_friend = 3
            store.mystery_points = 4
        if preset == "act4":
            store.alliance_darya = True
            store.saved_sergei_data = True
            store.affinity_animechnik = 4
            store.affinity_yuji = 4
            store.affinity_friend = 4
            store.affinity_darya = 3
            store.mystery_points = 6

screen chapters():
    tag menu
    default chap_tab = "act1"

    use game_menu("Выбор главы"):
        hbox:
            spacing 16
            for tid, tlabel in CHAPTER_TABS:
                textbutton tlabel:
                    action SetScreenVariable("chap_tab", tid)
                    background ("#2563eb" if chap_tab == tid else "#1a2a40")
                    hover_background "#3b82f6"
                    padding (28, 12)
                    text_size 25
                    text_color "#ffffff"

        text "Выберите главу для мгновенного перехода — нужные флаги сюжета выставятся автоматически." size 23 color "#cbd5e1"

        vbox:
            spacing 14
            xfill True
            for act_tag, ctitle, cdesc, clabel, ccol in CHAPTERS_BY_TAB[chap_tab]:
                $ jump_act = Start(clabel) if main_menu else Confirm("Перейти к главе «" + ctitle + "»?\nНесохранённый прогресс текущей сцены будет потерян.", Start(clabel))
                button:
                    action jump_act
                    xfill True
                    background "#152236"
                    hover_background "#243c60"
                    padding (24, 16)
                    hbox:
                        spacing 22
                        xfill True
                        frame:
                            xsize 128 ysize 46
                            yalign 0.5
                            background "#0e1726"
                            padding (8, 4)
                            text act_tag size 21 color ccol xalign 0.5 yalign 0.5
                        vbox:
                            spacing 5
                            xsize 960
                            text ctitle size 27 color "#ffffff"
                            text cdesc size 21 color "#94a3b8"
                        text "Перейти →" size 24 color ccol xalign 1.0 yalign 0.5

# --- Безопасные точки входа в главы (без лишнего стека вызовов) ---

label chap_01:
    jump start

label chap_02:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act1")
    show screen location_label
    jump yuji_scene

label chap_03:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act1")
    show screen location_label
    jump campus_week

label chap_04:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act2")
    show screen location_label
    jump act2_summon

label chap_05:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act2")
    show screen location_label
    jump act2_stadium_kalina

label chap_06:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act2")
    show screen location_label
    jump act2_yuji_assassin

label chap_07:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act3")
    show screen location_label
    jump act3_darya_rider

label chap_08:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act3")
    show screen location_label
    jump act3_lancer_council

label chap_09:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act3")
    show screen location_label
    jump act3_pre_raid

label chap_10:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act4")
    show screen location_label
    jump act3_crossroads

label chap_11:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act4")
    show screen location_label
    jump route_animechnik

label chap_12:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act4")
    show screen location_label
    jump route_yuji

label chap_13:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act4")
    show screen location_label
    jump route_friend

label chap_14:
    stop sound
    scene expression Solid("#0c111a")
    $ _prepare_chapter_state("act4")
    show screen location_label
    jump route_true_mystery
