# MACROPAD Hotkeys: Adobe Premiere Pro (Windows, default keyboard shortcuts)
# If you've remapped shortcuts in Premiere, change the keys below to match.

from adafruit_hid.keycode import Keycode

K = Keycode
MOD = K.CONTROL

app = {
    'name' : 'Win Premiere',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- marking
        (0x003000, 'In',     [K.I]),                # mark in
        (0x003000, 'Out',    [K.O]),                # mark out
        (0x302000, 'Marker', [K.M]),                # add marker
        # 2nd row ---------- move & cut
        (0x002040, '<Edit',  [K.UP_ARROW]),         # previous edit point
        (0x002040, 'Edit>',  [K.DOWN_ARROW]),       # next edit point
        (0x400000, 'Cut',    [MOD, K.K]),           # add edit at playhead (razor)
        # 3rd row ---------- ripple trim
        (0x300030, 'TrimQ',  [K.Q]),                # ripple trim previous edit to playhead
        (0x300030, 'TrimW',  [K.W]),                # ripple trim next edit to playhead
        (0x202020, 'Undo',   [MOD, K.Z]),
        # 4th row ---------- render & zoom
        (0x302000, 'Render', [K.ENTER]),            # render effects in to out
        (0x101040, 'Zoom-',  [K.MINUS]),            # zoom timeline out
        (0x101040, 'Zoom+',  [K.EQUALS]),           # zoom timeline in
        # Encoder button --- big knob = play/stop
        (0x000000, '', [K.SPACE]),
    ]
}
