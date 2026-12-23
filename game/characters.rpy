# Определения персонажей и их спрайтов с автоматическим фокусом говорящего

init python:
    def char_sprite(filename, tag):
        return At(
            Transform("images/characters/" + filename, xysize=(840, 1260), fit="contain"),
            speaker_focus_tf(tag)
        )

# --- Вика ---
image vika neutral = char_sprite("vika_neutral.png", "vika")
image vika smile = char_sprite("vika_smile.png", "vika")
image vika surprised = char_sprite("vika_surprised.png", "vika")
image vika worried = char_sprite("vika_worried.png", "vika")
image vika determined = char_sprite("vika_determined.png", "vika")

# --- Юдзи ---
image yudzi neutral = char_sprite("yudzi_neutral.png", "yudzi")
image yudzi smile = char_sprite("yudzi_smile.png", "yudzi")
image yudzi surprised = char_sprite("yudzi_surprised.png", "yudzi")
image yudzi worried = char_sprite("yudzi_worried.png", "yudzi")
image yudzi determined = char_sprite("yudzi_determined.png", "yudzi")

# --- Дарья ---
image darya neutral = char_sprite("darya_neutral.png", "darya")
image darya smirk = char_sprite("darya_smirk.png", "darya")
image darya annoyed = char_sprite("darya_annoyed.png", "darya")
image darya angry = char_sprite("darya_angry.png", "darya")
image darya shocked = char_sprite("darya_shocked.png", "darya")

# --- Друг детства ---
image friend neutral = char_sprite("drug_detstva_neutral.png", "friend")
image friend smile = char_sprite("drug_detstva_smile.png", "friend")
image friend worried = char_sprite("drug_detstva_worried.png", "friend")
image friend surprised = char_sprite("drug_detstva_surprised.png", "friend")
image friend determined = char_sprite("drug_detstva_determined.png", "friend")

# --- Преподаватель ---
image teacher neutral = char_sprite("prepodavatel_neutral.png", "teacher")
image teacher strict = char_sprite("prepodavatel_strict.png", "teacher")
image teacher smirk = char_sprite("prepodavatel_smirk.png", "teacher")
image teacher surprised = char_sprite("prepodavatel_surprised.png", "teacher")
image teacher angry = char_sprite("prepodavatel_angry.png", "teacher")

# --- Силуэты второстепенных студентов ---
image freshman neutral = char_sprite("freshman_silhouette.png", "freshman")
image classmate neutral = char_sprite("classmate_silhouette.png", "classmate")

# --- Персонажи с колбэком активного говорящего ---
define v = Character("Вика", color="#f5bfd0", callback=make_speaker_cb("vika"))
define y = Character("Юдзи", color="#a9c7eb", callback=make_speaker_cb("yudzi"))
define d = Character("Дарья", color="#f0cc8e", callback=make_speaker_cb("darya"))
define f = Character("Друг детства", color="#bde0a8", callback=make_speaker_cb("friend"))
define s = Character("Первокурсник", color="#d8dee8", callback=make_speaker_cb("freshman"))
define student = Character("Одногруппник", color="#d8dee8", callback=make_speaker_cb("classmate"))
define teacher = Character("Преподаватель", color="#cbd5e1", callback=make_speaker_cb("teacher"))
define narrator = Character(None, callback=make_speaker_cb(None))
