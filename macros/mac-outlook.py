# MACROPAD Hotkeys: Outlook (MacOS)

from adafruit_hid.keycode import Keycode

K = Keycode
CMD = K.COMMAND

app = {
    'name' : 'Mac Outlook',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- compose
        (0x002040, 'New',    [CMD, K.N]),
        (0x002040, 'Reply',  [CMD, K.R]),
        (0x002040, 'RplAll', [CMD, K.SHIFT, K.R]),
        # 2nd row ----------
        (0x002040, 'Fwd',    [CMD, K.J]),
        (0x003000, 'Send',   [CMD, K.RETURN]),
        (0x400000, 'Delete', [K.BACKSPACE]),
        # 3rd row ---------- triage
        (0x202020, 'Read',   [CMD, K.T]),
        (0x202020, 'Unread', [CMD, K.SHIFT, K.T]),
        (0x202020, 'Search', [K.OPTION, CMD, K.F]),
        # 4th row ---------- views
        (0x101040, 'Mail',   [CMD, K.ONE]),
        (0x101040, 'Cal',    [CMD, K.TWO]),
        (0x101040, 'People', [CMD, K.THREE]),
        # Encoder button --- (none)
    ]
}
