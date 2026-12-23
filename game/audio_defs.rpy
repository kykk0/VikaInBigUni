# Определения музыки (6 треков по ТЗ) и звуковых эффектов (12 SFX)

define audio.bgm_campus_morning = "audio/music/bgm_campus_morning.wav"
define audio.bgm_daily_life = "audio/music/bgm_daily_life.wav"
define audio.bgm_romance = "audio/music/bgm_romance.wav"
define audio.bgm_mystery_wing = "audio/music/bgm_mystery_wing.wav"
define audio.bgm_battle = "audio/music/bgm_battle.wav"
define audio.bgm_minigame = "audio/music/bgm_minigame.wav"

define audio.ui_hover = "audio/sfx/ui_hover.wav"
define audio.ui_click = "audio/sfx/ui_click.wav"
define audio.sfx_bell = "audio/sfx/sfx_bell.wav"
define audio.sfx_footsteps = "audio/sfx/sfx_footsteps.wav"
define audio.sfx_paper = "audio/sfx/sfx_paper.wav"
define audio.sfx_page_turn = "audio/sfx/sfx_page_turn.wav"
define audio.sfx_clock_tick = "audio/sfx/sfx_clock_tick.wav"
define audio.sfx_anomaly = "audio/sfx/sfx_anomaly.wav"
define audio.sfx_door_thud = "audio/sfx/sfx_door_thud.wav"
define audio.sfx_success = "audio/sfx/sfx_success.wav"
define audio.sfx_fail = "audio/sfx/sfx_fail.wav"
define audio.sfx_chatter = "audio/sfx/sfx_chatter.wav"

define config.main_menu_music = "audio/music/bgm_campus_morning.wav"

init python:
    style.button.hover_sound = "audio/sfx/ui_hover.wav"
    style.button.activate_sound = "audio/sfx/ui_click.wav"
