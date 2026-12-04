# MACROPAD Hotkeys: Google Chrome (MacOS)

from adafruit_hid.keycode import Keycode

K = Keycode
CMD = K.COMMAND

app = {
    'name' : 'Mac Chrome',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- navigation
        (0x004000, '< Back', [CMD, K.LEFT_BRACKET]),
        (0x004000, 'Fwd >',  [CMD, K.RIGHT_BRACKET]),
        (0x000040, 'Reload', [CMD, K.R]),
        # 2nd row ---------- tabs
        (0x202000, '< Tab',  [CMD, K.OPTION, K.LEFT_ARROW]),
        (0x202000, 'Tab >',  [CMD, K.OPTION, K.RIGHT_ARROW]),
        (0x202000, 'NewTab', [CMD, K.T]),
        # 3rd row ----------
        (0x302000, 'Reopen', [CMD, K.SHIFT, K.T]),         # reopen closed tab
        (0x000040, 'URL',    [CMD, K.L]),                  # focus address bar
        (0x000040, 'Find',   [CMD, K.F]),
        # 4th row ----------
        (0x200020, 'Incog',  [CMD, K.SHIFT, K.N]),
        (0x200020, 'DevTl',  [CMD, K.OPTION, K.I]),
        (0x000040, 'HardRl', [CMD, K.SHIFT, K.R]),         # reload, bypass cache
        # Encoder button --- close tab
        (0x000000, '', [CMD, K.W]),
    ]
}
