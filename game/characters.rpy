# Все 14 персонажей новеллы + 5 спрайтов массовки с автоматическим фокусом говорящего
# Для Вики реализована динамическая смена одежды через переменную vika_outfit ("casual" / "festive" / "street")

default vika_outfit = "casual"

init -4 python:
    def char_sprite(filename, tag):
        return At(
            Transform("images/characters/" + filename, xysize=(780, 1170), fit="contain"),
            speaker_focus_tf(tag)
        )

    def vika_outfit_sprite(emotion):
        t_festive = Transform("images/characters/vika_festive_" + emotion + ".png", xysize=(780, 1170), fit="contain")
        t_street = Transform("images/characters/vika_street_" + emotion + ".png", xysize=(780, 1170), fit="contain")
        t_casual = Transform("images/characters/vika_" + emotion + ".png", xysize=(780, 1170), fit="contain")
        return At(
            ConditionSwitch(
                "vika_outfit == 'festive'", t_festive,
                "vika_outfit == 'street'", t_street,
                "True", t_casual,
            ),
            speaker_focus_tf("vika")
        )

# --- 1. Вика (поддержка смены наряда!) ---
image vika neutral = vika_outfit_sprite("neutral")
image vika smile = vika_outfit_sprite("smile")
image vika surprised = vika_outfit_sprite("surprised")
image vika worried = vika_outfit_sprite("worried")
image vika determined = vika_outfit_sprite("determined")

# --- 2. Юдзи Балабанов ---
image yudzi neutral = char_sprite("yudzi_neutral.png", "yudzi")
image yudzi smile = char_sprite("yudzi_smile.png", "yudzi")
image yudzi surprised = char_sprite("yudzi_surprised.png", "yudzi")
image yudzi worried = char_sprite("yudzi_worried.png", "yudzi")
image yudzi determined = char_sprite("yudzi_determined.png", "yudzi")

# --- 3. Дарья Уруковна ---
image darya neutral = char_sprite("darya_neutral.png", "darya")
image darya smirk = char_sprite("darya_smirk.png", "darya")
image darya annoyed = char_sprite("darya_annoyed.png", "darya")
image darya angry = char_sprite("darya_angry.png", "darya")
image darya shocked = char_sprite("darya_shocked.png", "darya")

# --- 4. Друг детства ---
image friend neutral = char_sprite("drug_detstva_neutral.png", "friend")
image friend smile = char_sprite("drug_detstva_smile.png", "friend")
image friend worried = char_sprite("drug_detstva_worried.png", "friend")
image friend surprised = char_sprite("drug_detstva_surprised.png", "friend")
image friend determined = char_sprite("drug_detstva_determined.png", "friend")

# --- 5. Преподаватель ---
image teacher neutral = char_sprite("prepodavatel_neutral.png", "teacher")
image teacher strict = char_sprite("prepodavatel_strict.png", "teacher")
image teacher smirk = char_sprite("prepodavatel_smirk.png", "teacher")
image teacher surprised = char_sprite("prepodavatel_surprised.png", "teacher")
image teacher angry = char_sprite("prepodavatel_angry.png", "teacher")

# --- 6. Анимечник (Сейбер) — готов для будущих глав ---
image animechnik neutral = char_sprite("animechnik_neutral.png", "animechnik")
image animechnik smile = char_sprite("animechnik_smile.png", "animechnik")
image animechnik angry = char_sprite("animechnik_angry.png", "animechnik")
image animechnik surprised = char_sprite("animechnik_surprised.png", "animechnik")
image animechnik sad = char_sprite("animechnik_sad.png", "animechnik")

# --- 7. Лансер ---
image lancer neutral = char_sprite("lancer_neutral.png", "lancer")
image lancer confident = char_sprite("lancer_confident.png", "lancer")
image lancer stern = char_sprite("lancer_stern.png", "lancer")
image lancer angry = char_sprite("lancer_angry.png", "lancer")
image lancer sad = char_sprite("lancer_sad.png", "lancer")

# --- 8. Арчер ---
image archer neutral = char_sprite("archer_neutral.png", "archer")
image archer mocking = char_sprite("archer_mocking.png", "archer")
image archer angry = char_sprite("archer_angry.png", "archer")
image archer annoyed = char_sprite("archer_annoyed.png", "archer")
image archer shocked = char_sprite("archer_shocked.png", "archer")

# --- 9. Калина (Берсерк) ---
image kalina neutral = char_sprite("kalina_neutral.png", "kalina")
image kalina rage = char_sprite("kalina_rage.png", "kalina")
image kalina smirk = char_sprite("kalina_smirk.png", "kalina")
image kalina despair = char_sprite("kalina_despair.png", "kalina")
image kalina shocked = char_sprite("kalina_shocked.png", "kalina")

# --- 10. Райдер ---
image rider neutral = char_sprite("rider_neutral.png", "rider")
image rider proud = char_sprite("rider_proud.png", "rider")
image rider strict = char_sprite("rider_strict.png", "rider")
image rider angry = char_sprite("rider_angry.png", "rider")
image rider surprised = char_sprite("rider_surprised.png", "rider")

# --- 11. Unknown (Кастер) ---
image unknown neutral = char_sprite("unknown_neutral.png", "unknown")
image unknown smirk = char_sprite("unknown_smirk.png", "unknown")
image unknown serious = char_sprite("unknown_serious.png", "unknown")
image unknown surprised = char_sprite("unknown_surprised.png", "unknown")
image unknown angry = char_sprite("unknown_angry.png", "unknown")

# --- 12. Ассассин ---
image assassin neutral = char_sprite("assassin_neutral.png", "assassin")
image assassin playful = char_sprite("assassin_playful.png", "assassin")
image assassin angry = char_sprite("assassin_angry.png", "assassin")
image assassin surprised = char_sprite("assassin_surprised.png", "assassin")
image assassin sad = char_sprite("assassin_sad.png", "assassin")

# --- 13. Сергей ---
image sergey neutral = char_sprite("sergey_neutral.png", "sergey")
image sergey smirk = char_sprite("sergey_smirk.png", "sergey")
image sergey afraid = char_sprite("sergey_afraid.png", "sergey")
image sergey angry = char_sprite("sergey_angry.png", "sergey")
image sergey surprised = char_sprite("sergey_surprised.png", "sergey")

# --- 14. Преподавательница ---
image teacher_f neutral = char_sprite("prepodavatelnitsa_neutral.png", "teacher_f")
image teacher_f smile = char_sprite("prepodavatelnitsa_smile.png", "teacher_f")
image teacher_f angry = char_sprite("prepodavatelnitsa_angry.png", "teacher_f")
image teacher_f afraid = char_sprite("prepodavatelnitsa_afraid.png", "teacher_f")
image teacher_f sad = char_sprite("prepodavatelnitsa_sad.png", "teacher_f")

# --- Массовка (5 реальных спрайтов из «Рандом челиксы») ---
image freshman neutral = char_sprite("npc_guy_1.png", "freshman")
image classmate neutral = char_sprite("npc_guy_2.png", "classmate")
image npc_guy_3 neutral = char_sprite("npc_guy_3.png", "npc_guy_3")
image npc_girl_1 neutral = char_sprite("npc_girl_1.png", "npc_girl_1")
image npc_girl_2 neutral = char_sprite("npc_girl_2.png", "npc_girl_2")

# --- Определения персонажей с автоподсветкой активного говорящего ---
define v = Character("Вика", color="#f5bfd0", callback=make_speaker_cb("vika"))
define y = Character("Юдзи", color="#a9c7eb", callback=make_speaker_cb("yudzi"))
define d = Character("Дарья", color="#f0cc8e", callback=make_speaker_cb("darya"))
define f = Character("Друг детства", color="#bde0a8", callback=make_speaker_cb("friend"))
define s = Character("Первокурсник", color="#d8dee8", callback=make_speaker_cb("freshman"))
define student = Character("Одногруппник", color="#d8dee8", callback=make_speaker_cb("classmate"))
define teacher = Character("Преподаватель", color="#cbd5e1", callback=make_speaker_cb("teacher"))
define animechnik = Character("Анимечник", color="#93c5fd", callback=make_speaker_cb("animechnik"))
define lancer = Character("Лансер", color="#e2e8f0", callback=make_speaker_cb("lancer"))
define archer = Character("Арчер", color="#fca5a5", callback=make_speaker_cb("archer"))
define kalina = Character("Калина", color="#fdba74", callback=make_speaker_cb("kalina"))
define rider = Character("Райдер", color="#c4b5fd", callback=make_speaker_cb("rider"))
define unknown_char = Character("Unknown", color="#d8b4fe", callback=make_speaker_cb("unknown"))
define assassin = Character("Ассассин", color="#f9a8d4", callback=make_speaker_cb("assassin"))
define sergey = Character("Сергей", color="#99f6e4", callback=make_speaker_cb("sergey"))
define teacher_f = Character("Преподавательница", color="#fde68a", callback=make_speaker_cb("teacher_f"))
define narrator = Character(None, callback=make_speaker_cb(None))
