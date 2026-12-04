# MACROPAD Hotkeys: MacOS system shortcuts

from adafruit_hid.keycode import Keycode

K = Keycode
CMD = K.COMMAND

app = {
    'name' : 'Mac System',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- screenshots
        (0x203040, 'ShotAr', [CMD, K.SHIFT, K.FOUR]),          # drag to select area
        # Cmd+Shift+4, release, then Space switches to window-capture mode
        (0x203040, 'ShotWn', [CMD, K.SHIFT, K.FOUR, -K.FOUR, -K.SHIFT, -CMD, 0.2, K.SPACE]),
        (0x203040, 'ShotUI', [CMD, K.SHIFT, K.FIVE]),          # screenshot/record toolbar
        # 2nd row ----------
        (0x302000, 'Spotlt', [CMD, K.SPACE]),
        (0x302000, 'Emoji',  [K.CONTROL, CMD, K.SPACE]),
        (0x400000, 'Lock',   [K.CONTROL, CMD, K.Q]),
        # 3rd row ---------- windows
        (0x003020, 'Missn',  [K.CONTROL, K.UP_ARROW]),         # Mission Control
        (0x003020, 'AppWin', [K.CONTROL, K.DOWN_ARROW]),       # App Exposé
        (0x003020, 'Desktp', [K.F11]),                         # show desktop
        # 4th row ---------- spaces
        (0x101040, '<Space', [K.CONTROL, K.LEFT_ARROW]),
        (0x101040, 'Space>', [K.CONTROL, K.RIGHT_ARROW]),
        (0x400000, 'FQuit',  [CMD, K.OPTION, K.ESCAPE]),       # Force Quit dialog
        # Encoder button --- Spotlight
        (0x000000, '', [CMD, K.SPACE]),
    ]
}
