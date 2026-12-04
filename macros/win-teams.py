# MACROPAD Hotkeys: Microsoft Teams (Windows, new Teams)

from adafruit_hid.keycode import Keycode

CS = [Keycode.CONTROL, Keycode.SHIFT]  # Most Teams meeting shortcuts are Ctrl+Shift+<key>

app = {
    'name' : 'Win Teams',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- meeting controls
        (0x400000, 'Mute',  CS + [Keycode.M]),
        (0x400000, 'Video', CS + [Keycode.O]),
        (0x202060, 'Share', CS + [Keycode.E]),
        # 2nd row ----------
        (0x302000, 'Hand',  CS + [Keycode.K]),
        (0x202060, 'Blur',  CS + [Keycode.P]),
        (0x600000, 'Leave', CS + [Keycode.H]),
        # 3rd row ---------- incoming calls
        (0x004000, 'AccVid', CS + [Keycode.A]),
        (0x004000, 'AccAud', CS + [Keycode.S]),
        (0x400000, 'Declin', CS + [Keycode.D]),
        # 4th row ---------- navigation
        (0x101040, 'Chat',  [Keycode.CONTROL, Keycode.TWO]),
        (0x101040, 'Cal',   [Keycode.CONTROL, Keycode.FOUR]),
        (0x003030, 'PTT',   [Keycode.CONTROL, Keycode.SPACE]),  # hold to talk while muted
        # Encoder button --- big easy-to-hit mute toggle
        (0x000000, '', CS + [Keycode.M]),
    ]
}
