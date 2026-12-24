# Технические системы по ТЗ №2:
# 1) Счётчик симпатии и экран «Отношения»
# 2) Система смены одежды Вики с живым превью
# 3) Галерея CG-сцен и открытых финалов (persistent)

# --- 1. Счётчики симпатии и мистики ---
default affinity_animechnik = 0
default affinity_yuji = 0
default affinity_friend = 0
default affinity_darya = 0
default mystery_points = 0

init python:
    if persistent.unlocked_cgs is None:
        persistent.unlocked_cgs = set()
    if persistent.unlocked_endings is None:
        persistent.unlocked_endings = set()

    HERO_LABELS = {
        "animechnik": "Анимечник",
        "yuji": "Юдзи",
        "friend": "Друг детства",
        "darya": "Дарья",
    }

    def add_affinity(hero, delta=1, show_toast=True):
        var_name = "affinity_" + hero
        cur = getattr(store, var_name, 0)
        setattr(store, var_name, max(0, cur + delta))
        if show_toast and delta != 0:
            sign = "+" if delta > 0 else ""
            renpy.notify("{} {}{} ♥".format(HERO_LABELS.get(hero, hero), sign, delta))

    def add_mystery(delta=1, show_toast=True):
        store.mystery_points = max(0, store.mystery_points + delta)
        if show_toast and delta > 0:
            renpy.notify("Мистическая нить +{} ✦".format(delta))

    def unlock_cg(cg_id):
        if persistent.unlocked_cgs is None:
            persistent.unlocked_cgs = set()
        if cg_id not in persistent.unlocked_cgs:
            persistent.unlocked_cgs.add(cg_id)
            renpy.save_persistent()

    def unlock_ending(ending_id):
        if persistent.unlocked_endings is None:
            persistent.unlocked_endings = set()
        if ending_id not in persistent.unlocked_endings:
            persistent.unlocked_endings.add(ending_id)
            renpy.save_persistent()

    # Каталог CG-сцен (7 иллюстраций 1920x1080)
    GALLERY_CGS = [
        {
            "id": "cg_old_wing_clock",
            "title": "Старое крыло · Сбой времени",
            "desc": "Вечерний коридор старого крыла, где часы показывают неверную дату.",
            "image": "images/cg/cg_old_wing_clock.png",
            "hint": "Акт I · сцена в Старом крыле.",
        },
        {
            "id": "cg_summon_saber",
            "title": "Призыв Сейбера",
            "desc": "Первое появление Анимечника с мечом Ладожской улицы в старой аудитории.",
            "image": "images/cg/cg_summon_saber.png",
            "hint": "Акт II · сцена призыва.",
        },
        {
            "id": "cg_stadium_kalina",
            "title": "Матч против Берсерка",
            "desc": "Ночное столкновение на университетском стадионе с легендарным футболистом Калиной.",
            "image": "images/cg/cg_stadium_kalina.png",
            "hint": "Акт II · бой на стадионе.",
        },
        {
            "id": "cg_route_animechnik",
            "title": "Рут Анимечника",
            "desc": "Вечерняя прогулка на закате по осенней Ладожской улице.",
            "image": "images/cg/cg_route_animechnik.png",
            "hint": "Акт IV · ветка Анимечника.",
        },
        {
            "id": "cg_route_yuji",
            "title": "Рут Юдзи Балабанова",
            "desc": "Тихий вечер в аудитории и одни наушники на двоих.",
            "image": "images/cg/cg_route_yuji.png",
            "hint": "Акт IV · ветка Юдзи.",
        },
        {
            "id": "cg_route_friend",
            "title": "Рут Друга детства",
            "desc": "Осенний двор университета под падающими золотыми листьями.",
            "image": "images/cg/cg_route_friend.png",
            "hint": "Акт IV · ветка Друга детства.",
        },
        {
            "id": "cg_true_ending",
            "title": "Конец цикла 2013–2033",
            "desc": "Снятие печатей Святого тубуса и прощание со Слугами в зале под старым крылом.",
            "image": "images/cg/cg_true_ending.png",
            "hint": "Акт IV · Истинный мистический финал.",
        },
    ]

    # Каталог финалов по ТЗ (3 романтических, 2 нейтральных, 1 мистический/истинный + пролог)
    GALLERY_ENDINGS = [
        ("end_prolog", "Пролог: Порог перед призывом", "Акт I · Пролог", "Завершите первую учебную неделю до звука за дверью аудитории."),
        ("end_rom_animechnik", "Меч Ладожской улицы", "Романтический финал 1", "Пройдите ветку Анимечника с высокой симпатией."),
        ("end_rom_yuji", "Тишина вдвоём", "Романтический финал 2", "Пройдите ветку Юдзи с высокой симпатией."),
        ("end_rom_friend", "Взрослый выбор", "Романтический финал 3", "Пройдите ветку Друга детства и остановите Лансер."),
        ("end_neutral_1", "Обычный семестр", "Нейтральный финал 1", "Завершите историю без выхода на романтический рут."),
        ("end_neutral_2", "После бури", "Нейтральный финал 2", "Откажитесь от использования Святого тубуса."),
        ("end_true_mystery", "Шестая война · Истинный финал", "Мистический / Истинный", "Соберите все мистические улики и раскройте тайну Святого тубуса."),
    ]

    VIKA_OUTFITS = [
        ("casual", "Повседневный", "Нежно-голубой кардиган и тёмно-синяя юбка — классика для пар."),
        ("festive", "Праздничный", "Бордовый кардиган и глубокий сливовый тон — нарядный образ."),
        ("street", "Прогулочный", "Оливковый кардиган и графитовая юбка — уютный городской стиль."),
    ]

# --- 2. Экран смены одежды Вики ---
screen wardrobe_choice_screen():
    modal True
    zorder 50

    add Solid("#090f18cc")

    frame:
        xalign 0.5 yalign 0.5
        xsize 1480 ysize 920
        background "#101a28f5"
        padding (44, 34)

        hbox:
            spacing 44
            xfill True yfill True

            frame:
                xsize 500 yfill True
                background "#182638"
                padding (16, 16)
                vbox:
                    xalign 0.5 yalign 0.5 spacing 10
                    add ConditionSwitch(
                        "vika_outfit == 'festive'", Transform("images/characters/vika_festive_smile.png", xysize=(450, 675), fit="contain"),
                        "vika_outfit == 'street'", Transform("images/characters/vika_street_smile.png", xysize=(450, 675), fit="contain"),
                        "True", Transform("images/characters/vika_smile.png", xysize=(450, 675), fit="contain"),
                    ) xalign 0.5

            vbox:
                spacing 18
                xfill True yalign 0.5
                text "Выбор наряда Вики" size 46 color "#ffffff"
                text "Наряд отражается на спрайте Вики и может влиять на реакции персонажей." size 25 color "#cbd5e1"

                null height 4
                for oid, oname, odesc in VIKA_OUTFITS:
                    $ selected = (vika_outfit == oid)
                    button:
                        xfill True
                        background ("#23476e" if selected else "#192638")
                        hover_background ("#2c5887" if selected else "#253852")
                        padding (26, 16)
                        action SetVariable("vika_outfit", oid)
                        vbox:
                            spacing 6
                            hbox:
                                xfill True
                                text oname size 30 color ("#fde68a" if selected else "#ffffff")
                                if selected:
                                    text "Выбрано ✓" size 25 color "#86efac" xalign 1.0 yalign 0.5
                            text odesc size 23 color "#cbd5e1"

                null height 8
                textbutton "Подтвердить наряд":
                    action Return(vika_outfit)
                    xalign 0.0
                    background "#2563eb"
                    hover_background "#3b82f6"
                    padding (40, 16)
                    text_size 30
                    text_color "#ffffff"

label choose_vika_outfit:
    call screen wardrobe_choice_screen
    $ renpy.sound.play("audio/sfx/sfx_success.wav")
    return

# --- 3. Экран «Отношения» (счётчики симпатии и мистики) ---
screen relationships():
    tag menu
    use game_menu("Отношения"):
        text "Симпатия романтических героев и прогресс мистической линии." size 26 color "#cbd5e1"

        vbox:
            spacing 16
            xfill True
            for title, val, vmax, col in [
                ("Анимечник (Сейбер)", affinity_animechnik, 10, "#93c5fd"),
                ("Юдзи Балабанов", affinity_yuji, 10, "#60a5fa"),
                ("Друг детства", affinity_friend, 10, "#86efac"),
                ("Дарья Уруковна (соперничество / интерес)", affinity_darya, 10, "#f0cc8e"),
                ("Мистическая линия (улики и загадки)", mystery_points, 10, "#d8b4fe"),
            ]:
                frame:
                    background "#152133"
                    padding (26, 16)
                    xfill True
                    vbox:
                        spacing 10
                        hbox:
                            xfill True
                            text title size 28 color col
                            text "[val] / [vmax]" size 26 color "#f8fafc" xalign 1.0
                        bar:
                            value StaticValue(min(val, vmax), vmax)
                            xsize 1310 ysize 18
                            left_bar Solid(col)
                            right_bar Solid("#0b121e")

            $ cur_outfit_name = dict([(o[0], o[1]) for o in VIKA_OUTFITS]).get(vika_outfit, "Повседневный")
            frame:
                background "#152030"
                padding (26, 14)
                xfill True
                text "Текущий наряд Вики: [cur_outfit_name]" size 26 color "#f5bfd0"

# --- 4. Галерея CG-сцен и открытых финалов ---
screen cg_viewer(cg_info):
    modal True
    zorder 150
    add Solid("#000000e8")
    add cg_info["image"] xysize (1600, 900) fit "contain" xalign 0.5 yalign 0.46
    frame:
        xalign 0.5 yalign 0.96
        background "#0d1521e0"
        padding (34, 16)
        hbox:
            spacing 36
            vbox:
                text cg_info["title"] size 30 color "#ffffff"
                text cg_info["desc"] size 23 color "#cbd5e1"
            textbutton "Закрыть":
                action Hide("cg_viewer")
                yalign 0.5
                background "#2563eb"
                hover_background "#3b82f6"
                padding (26, 12)
                text_size 26
    key "game_menu" action Hide("cg_viewer")

screen gallery():
    tag menu
    default gal_tab = "cg"

    use game_menu("Галерея"):
        hbox:
            spacing 20
            textbutton "CG-сцены":
                action SetScreenVariable("gal_tab", "cg")
                background ("#2563eb" if gal_tab == "cg" else "#1c2b40")
                hover_background "#3b82f6"
                padding (28, 12)
                text_size 26
                text_color "#ffffff"
            textbutton "Открытые финалы":
                action SetScreenVariable("gal_tab", "endings")
                background ("#2563eb" if gal_tab == "endings" else "#1c2b40")
                hover_background "#3b82f6"
                padding (28, 12)
                text_size 26
                text_color "#ffffff"

        if gal_tab == "cg":
            $ unlocked_cgs = persistent.unlocked_cgs or set()
            $ cg_count = len(unlocked_cgs)
            $ cg_total = len(GALLERY_CGS)
            text "Открыто CG-сцен: [cg_count] из [cg_total]" size 24 color "#cbd5e1"

            vbox:
                spacing 18
                xfill True
                for cg_row in [GALLERY_CGS[:4], GALLERY_CGS[4:]]:
                    hbox:
                        spacing 16
                        xalign 0.5
                        for cg in cg_row:
                            $ is_open = cg["id"] in unlocked_cgs
                            button:
                                xsize 324 ysize 255
                                background ("#1b2a40" if is_open else "#131c29")
                                hover_background ("#294163" if is_open else "#131c29")
                                padding (12, 12)
                                action (Show("cg_viewer", cg_info=cg) if is_open else NullAction())
                                vbox:
                                    spacing 8
                                    xfill True
                                    if is_open:
                                        add cg["image"] xysize (300, 168) fit "cover" xalign 0.5
                                        text cg["title"] size 20 color "#ffffff" xalign 0.5 text_align 0.5 xmaximum 300
                                    else:
                                        frame:
                                            xsize 300 ysize 168
                                            background "#0d141f"
                                            xalign 0.5
                                            vbox:
                                                xalign 0.5 yalign 0.5 spacing 6
                                                text "Закрыто" size 25 color "#64748b" xalign 0.5
                                                text cg["hint"] size 17 color "#475569" xalign 0.5 text_align 0.5 xmaximum 276
                                        text cg["title"] size 20 color "#64748b" xalign 0.5 text_align 0.5 xmaximum 300
        else:
            $ unlocked_ends = persistent.unlocked_endings or set()
            $ end_count = len(unlocked_ends)
            $ end_total = len(GALLERY_ENDINGS)
            text "Открыто финалов: [end_count] из [end_total]" size 24 color "#cbd5e1"

            viewport:
                xfill True
                ysize 640
                mousewheel True
                draggable True
                vbox:
                    spacing 12
                    xfill True
                    for eid, etitle, etype, ehint in GALLERY_ENDINGS:
                        $ is_done = eid in unlocked_ends
                        frame:
                            background ("#16382b" if is_done else "#151f2e")
                            padding (24, 14)
                            xfill True
                            hbox:
                                xfill True
                                vbox:
                                    spacing 4
                                    text (etitle if is_done else "???") size 26 color ("#86efac" if is_done else "#94a3b8")
                                    text (etype + " · " + ehint) size 21 color "#cbd5e1" xmaximum 1080
                                text ("Открыт ✓" if is_done else "Не открыт") size 23 color ("#86efac" if is_done else "#64748b") xalign 1.0 yalign 0.5
