# MACROPAD Hotkeys: Outlook (Windows)

from adafruit_hid.keycode import Keycode

K = Keycode
CTL = K.CONTROL

app = {
    'name' : 'Win Outlook',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- compose
        (0x002040, 'New',    [CTL, K.N]),
        (0x002040, 'Reply',  [CTL, K.R]),
        (0x002040, 'RplAll', [CTL, K.SHIFT, K.R]),
        # 2nd row ----------
        (0x002040, 'Fwd',    [CTL, K.F]),
        (0x003000, 'Send',   [CTL, K.ENTER]),
        (0x400000, 'Delete', [K.DELETE]),
        # 3rd row ---------- triage
        (0x202020, 'Read',   [CTL, K.Q]),
        (0x202020, 'Unread', [CTL, K.U]),
        (0x202020, 'Search', [CTL, K.E]),
        # 4th row ---------- views
        (0x101040, 'Mail',   [CTL, K.ONE]),
        (0x101040, 'Cal',    [CTL, K.TWO]),
        (0x101040, 'People', [CTL, K.THREE]),
        # Encoder button --- (none)
    ]
}
