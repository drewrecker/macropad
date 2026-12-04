# MACROPAD Hotkeys: Claude Code (terminal / desktop app, any OS)
# Strings are typed; a trailing '\n' presses Enter. /clear is typed WITHOUT
# Enter so a stray press can't wipe your context.

from adafruit_hid.keycode import Keycode

K = Keycode
ESC = K.ESCAPE

app = {
    'name' : 'Claude Code',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- control
        (0x400000, 'Stop',   [ESC]),                          # interrupt Claude
        (0x302000, 'Rewind', [ESC, -ESC, 0.1, ESC]),          # Esc Esc: rewind/edit earlier msg
        (0x200030, 'Mode',   [K.SHIFT, K.TAB]),               # cycle permission/plan mode
        # 2nd row ---------- answer prompts
        (0x003000, 'OK',     [K.ENTER]),                      # accept highlighted option
        (0x003000, 'Contin', ['continue\n']),
        (0x400000, 'Ctrl-C', [K.CONTROL, K.C]),
        # 3rd row ---------- context
        (0x002040, 'Compct', ['/compact\n']),
        (0x002040, 'Contxt', ['/context\n']),
        (0x302000, 'Clear',  ['/clear']),                     # review, then Enter
        # 4th row ---------- sessions
        (0x101040, 'Resume', ['/resume\n']),
        (0x101040, 'Model',  ['/model\n']),
        (0x101040, 'Hndoff', ['/handoff\n']),
        # Encoder button --- big knob = stop
        (0x000000, '', [ESC]),
    ]
}
