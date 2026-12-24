define config.name = "Вика в большом университете"
define config.version = "1.0"
define build.name = "VikaInBigUni"
define config.has_sound = True
define config.has_music = True
define config.has_voice = False
define config.save_directory = "vika-university-demo"
define config.window_title = "Вика в большом университете"
define config.window_icon = "images/ui/window_icon.png"

define config.default_music_volume = 0.72
define config.default_sfx_volume = 0.85

define config.history_length = 250
define config.check_conflicting_properties = True
define config.screen_width = 1920
define config.screen_height = 1080
define config.thumbnail_width = 320
define config.thumbnail_height = 180

init python:
    def _sync_save_name():
        loc = getattr(store, "location_name", "")
        if loc:
            store.save_name = loc
        elif not getattr(store, "save_name", ""):
            store.save_name = "Вика в большом университете"

    if _sync_save_name not in config.interact_callbacks:
        config.interact_callbacks.append(_sync_save_name)

    build.classify('**~', None)
    build.classify('**.bak', None)
    build.classify('**/.**', None)
    build.classify('**/#**', None)
    build.classify('**/thumbs.db', None)
    build.classify('icon.ico', None)
    build.classify('Launch-Vika.cmd', None)
    build.classify('game/test_story.rpy', None)
    build.classify('game/test_story.rpyc', None)
    build.classify('game/images/**', 'archive')
    build.classify('game/audio/**', 'archive')
    build.documentation('README.md')
