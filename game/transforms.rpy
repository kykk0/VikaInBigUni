# Позиции персонажей на сцене, переходы и ATL-анимации

define fade_scene = Fade(0.32, 0.10, 0.32)
define dissolve_fast = Dissolve(0.22)
define dissolve_slow = Dissolve(0.70)
define flash_anomaly = Fade(0.08, 0.04, 0.38, color="#8ea8ff")

default current_speaker = None
default ambient_mode = "none"

init -10 python:
    def make_speaker_cb(tag):
        def _cb(event, interact=True, **kwargs):
            if event == "begin":
                store.current_speaker = tag
        return _cb

    def speaker_focus_fn(tag):
        def _fn(trans, st, at):
            sp = store.current_speaker
            if sp is None or sp == tag:
                trans.matrixcolor = IdentityMatrix()
            else:
                trans.matrixcolor = BrightnessMatrix(-0.15) * SaturationMatrix(0.84)
            return 0.06
        return _fn

init -5:
    transform speaker_focus_tf(tag):
        function speaker_focus_fn(tag)

# --- Базовые позиции на экране (1920x1080) ---
# Все спрайты имеют xysize (840, 1260), якорь по центру снизу (0.5, 1.0), ypos 1245

transform pos_far_left:
    anchor (0.5, 1.0)
    ypos 1245
    alpha 1.0
    zoom 1.0
    ease 0.45 xpos 0.15
    block:
        ease 1.9 yoffset -5
        ease 1.9 yoffset 0
        repeat

transform pos_left:
    anchor (0.5, 1.0)
    ypos 1245
    alpha 1.0
    zoom 1.0
    ease 0.45 xpos 0.24
    block:
        ease 1.85 yoffset -5
        ease 1.85 yoffset 0
        repeat

transform pos_mid_left:
    anchor (0.5, 1.0)
    ypos 1245
    alpha 1.0
    zoom 1.0
    ease 0.45 xpos 0.35
    block:
        ease 1.85 yoffset -5
        ease 1.85 yoffset 0
        repeat

transform pos_center:
    anchor (0.5, 1.0)
    ypos 1245
    alpha 1.0
    zoom 1.0
    ease 0.45 xpos 0.50
    block:
        ease 1.9 yoffset -5
        ease 1.9 yoffset 0
        repeat

transform pos_mid_right:
    anchor (0.5, 1.0)
    ypos 1245
    alpha 1.0
    zoom 1.0
    ease 0.45 xpos 0.65
    block:
        ease 1.85 yoffset -5
        ease 1.85 yoffset 0
        repeat

transform pos_right:
    anchor (0.5, 1.0)
    ypos 1245
    alpha 1.0
    zoom 1.0
    ease 0.45 xpos 0.76
    block:
        ease 1.85 yoffset -5
        ease 1.85 yoffset 0
        repeat

transform pos_far_right:
    anchor (0.5, 1.0)
    ypos 1245
    alpha 1.0
    zoom 1.0
    ease 0.45 xpos 0.85
    block:
        ease 1.9 yoffset -5
        ease 1.9 yoffset 0
        repeat

# --- Входы и выходы ---

transform enter_left(target_x=0.24):
    anchor (0.5, 1.0)
    ypos 1245
    xpos -0.14
    alpha 0.0
    zoom 1.0
    easeout_cubic 0.55 xpos target_x alpha 1.0
    block:
        ease 1.85 yoffset -5
        ease 1.85 yoffset 0
        repeat

transform enter_right(target_x=0.76):
    anchor (0.5, 1.0)
    ypos 1245
    xpos 1.14
    alpha 0.0
    zoom 1.0
    easeout_cubic 0.55 xpos target_x alpha 1.0
    block:
        ease 1.85 yoffset -5
        ease 1.85 yoffset 0
        repeat

transform enter_center:
    anchor (0.5, 1.0)
    ypos 1275
    xpos 0.50
    alpha 0.0
    zoom 0.98
    easeout_cubic 0.45 ypos 1245 alpha 1.0 zoom 1.0
    block:
        ease 1.9 yoffset -5
        ease 1.9 yoffset 0
        repeat

transform exit_left:
    easein_cubic 0.45 xpos -0.16 alpha 0.0

transform exit_right:
    easein_cubic 0.45 xpos 1.16 alpha 0.0

transform step_closer(target_x=0.50):
    anchor (0.5, 1.0)
    ypos 1245
    ease 0.50 xpos target_x zoom 1.08
    block:
        ease 1.8 yoffset -4
        ease 1.8 yoffset 0
        repeat

# --- Экспрессивные микро-анимации (накладываются поверх позиции) ---

transform anim_hop:
    ease 0.11 yoffset -28
    ease 0.13 yoffset 0
    ease 0.08 yoffset -10
    ease 0.09 yoffset 0
    block:
        ease 1.85 yoffset -5
        ease 1.85 yoffset 0
        repeat

transform anim_nod:
    ease 0.14 yoffset 18
    ease 0.16 yoffset 0
    block:
        ease 1.85 yoffset -5
        ease 1.85 yoffset 0
        repeat

transform anim_shake:
    linear 0.05 xoffset -13
    linear 0.05 xoffset 13
    linear 0.05 xoffset -9
    linear 0.05 xoffset 9
    linear 0.05 xoffset -4
    linear 0.05 xoffset 0
    block:
        ease 1.85 yoffset -5
        ease 1.85 yoffset 0
        repeat

transform anim_lean_in:
    ease 0.22 zoom 1.05
    ease 0.28 zoom 1.00
    block:
        ease 1.85 yoffset -5
        ease 1.85 yoffset 0
        repeat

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
    yoffset 14 alpha 0.0
    easeout_cubic 0.24 yoffset 0 alpha 1.0

transform choice_pop_in(delay_t=0.0):
    alpha 0.0 yoffset 16
    pause delay_t
    easeout_cubic 0.24 alpha 1.0 yoffset 0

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
