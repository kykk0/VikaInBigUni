# Позиции персонажей на сцене, переходы и ATL-анимации (без мигания и выхода за границы окна)

define fade_scene = Fade(0.32, 0.10, 0.32)
define dissolve_fast = Dissolve(0.22)
define dissolve_slow = Dissolve(0.70)
define flash_anomaly = Fade(0.08, 0.04, 0.38, color="#8ea8ff")

default current_speaker = None
default ambient_mode = "none"

init -10 python:
    class SpeakerCallback(object):
        def __init__(self, tag):
            self.tag = tag

        def __call__(self, event, interact=True, **kwargs):
            if event == "begin":
                store.current_speaker = self.tag

    class SpeakerFocusFn(object):
        def __init__(self, tag):
            self.tag = tag

        def __call__(self, trans, st, at):
            sp = store.current_speaker
            should_dim = (sp is not None and sp != self.tag)
            prev = getattr(trans, "_last_dim_state", None)
            if prev != should_dim:
                trans._last_dim_state = should_dim
                if should_dim:
                    trans.matrixcolor = BrightnessMatrix(-0.15) * SaturationMatrix(0.84)
                else:
                    trans.matrixcolor = IdentityMatrix()
            return 0.12

    def make_speaker_cb(tag):
        return SpeakerCallback(tag)

    def speaker_focus_fn(tag):
        return SpeakerFocusFn(tag)

init -5:
    transform speaker_focus_tf(tag):
        function speaker_focus_fn(tag)

# --- Базовые позиции на экране (1920x1080) ---
# Все спрайты имеют xysize (780, 1170), якорь (0.5, 1.0), ypos 1215 -> верх кадра на +45px (голова никогда не обрезается!)

transform pos_far_left:
    anchor (0.5, 1.0)
    ypos 1215
    alpha 1.0
    zoom 1.0
    ease 0.42 xpos 0.15

transform pos_left:
    anchor (0.5, 1.0)
    ypos 1215
    alpha 1.0
    zoom 1.0
    ease 0.42 xpos 0.24

transform pos_mid_left:
    anchor (0.5, 1.0)
    ypos 1215
    alpha 1.0
    zoom 1.0
    ease 0.42 xpos 0.35

transform pos_center:
    anchor (0.5, 1.0)
    ypos 1215
    alpha 1.0
    zoom 1.0
    ease 0.42 xpos 0.50

transform pos_mid_right:
    anchor (0.5, 1.0)
    ypos 1215
    alpha 1.0
    zoom 1.0
    ease 0.42 xpos 0.65

transform pos_right:
    anchor (0.5, 1.0)
    ypos 1215
    alpha 1.0
    zoom 1.0
    ease 0.42 xpos 0.76

transform pos_far_right:
    anchor (0.5, 1.0)
    ypos 1215
    alpha 1.0
    zoom 1.0
    ease 0.42 xpos 0.85

# --- Входы и выходы ---

transform enter_left(target_x=0.24):
    anchor (0.5, 1.0)
    ypos 1215
    xpos -0.14
    alpha 0.0
    zoom 1.0
    easeout_cubic 0.50 xpos target_x alpha 1.0

transform enter_right(target_x=0.76):
    anchor (0.5, 1.0)
    ypos 1215
    xpos 1.14
    alpha 0.0
    zoom 1.0
    easeout_cubic 0.50 xpos target_x alpha 1.0

transform enter_center:
    anchor (0.5, 1.0)
    ypos 1245
    xpos 0.50
    alpha 0.0
    zoom 0.98
    easeout_cubic 0.42 ypos 1215 alpha 1.0 zoom 1.0

transform exit_left:
    easein_cubic 0.42 xpos -0.16 alpha 0.0

transform exit_right:
    easein_cubic 0.42 xpos 1.16 alpha 0.0

# Приближение: зум 1.05 + смещение ypos 1265, чтобы голова оставалась строго внутри окна (+36px от верхнего края)
transform step_closer(target_x=0.50):
    anchor (0.5, 1.0)
    alpha 1.0
    ease 0.48 xpos target_x ypos 1265 zoom 1.05

# --- Экспрессивные однократные микро-анимации (не конфликтуют с позициями и не вызывают мигания) ---

transform anim_hop:
    yoffset 0
    ease 0.11 yoffset -20
    ease 0.13 yoffset 0
    ease 0.08 yoffset -8
    ease 0.09 yoffset 0

transform anim_nod:
    yoffset 0
    ease 0.14 yoffset 16
    ease 0.16 yoffset 0

transform anim_shake:
    xoffset 0
    linear 0.05 xoffset -11
    linear 0.05 xoffset 11
    linear 0.05 xoffset -7
    linear 0.05 xoffset 7
    linear 0.05 xoffset -3
    linear 0.05 xoffset 0

transform anim_lean_in:
    ease 0.22 zoom 1.03 ypos 1245
    ease 0.28 zoom 1.00 ypos 1215

# --- Камера и UI-анимации ---

transform bg_ken_burns:
    align (0.5, 0.5)
    zoom 1.03
    linear 16.0 zoom 1.09 xoffset -18
    linear 16.0 zoom 1.03 xoffset 12
    repeat

transform shake_camera:
    xoffset 0 yoffset 0
    linear 0.04 xoffset -14 yoffset 8
    linear 0.04 xoffset 14 yoffset -8
    linear 0.04 xoffset -10 yoffset -6
    linear 0.04 xoffset 10 yoffset 6
    linear 0.04 xoffset -5 yoffset 3
    linear 0.04 xoffset 0 yoffset 0

transform location_slide_in:
    xoffset 55 alpha 0.0
    easeout_cubic 0.40 xoffset 0 alpha 1.0

transform window_fade_in:
    yoffset 10 alpha 0.0
    easeout_cubic 0.20 yoffset 0 alpha 1.0

transform choice_pop_in(delay_t=0.0):
    alpha 0.0 yoffset 14
    pause delay_t
    easeout_cubic 0.22 alpha 1.0 yoffset 0

# --- Атмосферные частицы ---

transform leaf_drift(start_x, start_y, drift_x, dur, delay_t, sc):
    xpos start_x ypos start_y
    zoom sc
    rotate 0
    alpha 0.0
    pause delay_t
    block:
        xpos start_x ypos start_y rotate 0 alpha 0.0
        parallel:
            linear dur xpos (start_x + drift_x) ypos 1.12
        parallel:
            linear dur rotate 290
        parallel:
            linear (dur * 0.15) alpha 0.85
            pause (dur * 0.68)
            linear (dur * 0.17) alpha 0.0
        repeat

transform mote_float(start_x, start_y, dur, delay_t, sc):
    xpos start_x ypos start_y
    zoom sc
    alpha 0.0
    pause delay_t
    block:
        xpos start_x ypos start_y alpha 0.0
        parallel:
            ease (dur * 0.5) xpos (start_x + 0.03) ypos (start_y - 0.08)
            ease (dur * 0.5) xpos (start_x - 0.02) ypos (start_y - 0.16)
        parallel:
            linear (dur * 0.25) alpha 0.65
            pause (dur * 0.50)
            linear (dur * 0.25) alpha 0.0
        repeat

screen ambient_particles():
    zorder 4
    if ambient_mode == "autumn":
        add "images/ui/leaf_gold.png" at leaf_drift(0.10, -0.08, 0.22, 10.5, 0.0, 0.72)
        add "images/ui/leaf_amber.png" at leaf_drift(0.32, -0.10, 0.26, 12.0, 2.2, 0.60)
        add "images/ui/leaf_gold.png" at leaf_drift(0.58, -0.06, 0.18, 9.8, 4.1, 0.55)
        add "images/ui/leaf_amber.png" at leaf_drift(0.78, -0.09, 0.20, 11.4, 1.3, 0.68)
        add "images/ui/leaf_gold.png" at leaf_drift(0.22, -0.07, 0.24, 13.0, 6.0, 0.50)
        add "images/ui/leaf_amber.png" at leaf_drift(0.68, -0.08, 0.16, 10.2, 7.5, 0.62)
    elif ambient_mode == "sunlight":
        add "images/ui/dust_mote.png" at mote_float(0.16, 0.55, 7.5, 0.0, 0.55)
        add "images/ui/dust_mote.png" at mote_float(0.34, 0.42, 8.8, 1.5, 0.42)
        add "images/ui/dust_mote.png" at mote_float(0.52, 0.60, 7.2, 3.0, 0.50)
        add "images/ui/dust_mote.png" at mote_float(0.74, 0.38, 9.2, 0.8, 0.45)
        add "images/ui/dust_mote.png" at mote_float(0.86, 0.58, 8.0, 4.2, 0.38)
        add "images/ui/dust_mote.png" at mote_float(0.25, 0.68, 9.5, 2.4, 0.35)
    elif ambient_mode == "mystery":
        add "images/ui/vignette_dark.png" xysize (1920, 1080)
        add "images/ui/dust_cold.png" at mote_float(0.14, 0.62, 6.8, 0.0, 0.52)
        add "images/ui/dust_cold.png" at mote_float(0.38, 0.48, 7.6, 1.4, 0.44)
        add "images/ui/dust_cold.png" at mote_float(0.60, 0.66, 6.4, 2.8, 0.58)
        add "images/ui/dust_cold.png" at mote_float(0.82, 0.44, 7.9, 0.9, 0.46)
        add "images/ui/dust_cold.png" at mote_float(0.27, 0.34, 8.2, 3.7, 0.40)
        add "images/ui/dust_cold.png" at mote_float(0.71, 0.72, 7.1, 2.1, 0.48)
