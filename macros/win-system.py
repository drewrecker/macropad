# MACROPAD Hotkeys: Windows system shortcuts

from adafruit_hid.keycode import Keycode

K = Keycode
WIN = K.WINDOWS

app = {
    'name' : 'Win System',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ----------
        (0x203040, 'Snip',   [WIN, K.SHIFT, K.S]),             # Snipping Tool
        (0x400000, 'Lock',   [WIN, K.L]),
        (0x302000, 'Emoji',  [WIN, K.PERIOD]),
        # 2nd row ---------- windows
        (0x003020, 'TaskVw', [WIN, K.TAB]),
        (0x003020, 'Desktp', [WIN, K.D]),
        (0x003020, 'Files',  [WIN, K.E]),                      # File Explorer
        # 3rd row ---------- virtual desktops
        (0x101040, '<Desk',  [WIN, K.CONTROL, K.LEFT_ARROW]),
        (0x101040, 'Desk>',  [WIN, K.CONTROL, K.RIGHT_ARROW]),
        (0x101040, 'NewDsk', [WIN, K.CONTROL, K.D]),
        # 4th row ----------
        (0x302000, 'Clipbd', [WIN, K.V]),                      # clipboard history
        (0x202020, 'Setngs', [WIN, K.I]),
        (0x400000, 'TaskMg', [K.CONTROL, K.SHIFT, K.ESCAPE]),
        # Encoder button --- Windows search
        (0x000000, '', [WIN, K.S]),
    ]
}
