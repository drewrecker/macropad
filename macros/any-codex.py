# MACROPAD Hotkeys: OpenAI Codex CLI (any OS)
# Strings are typed; a trailing '\n' presses Enter. /new is typed WITHOUT
# Enter so a stray press can't drop your session.

from adafruit_hid.keycode import Keycode

K = Keycode
ESC = K.ESCAPE

app = {
    'name' : 'Codex',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- control
        (0x400000, 'Stop',   [ESC]),                          # interrupt the agent
        (0x302000, 'Back',   [ESC, -ESC, 0.1, ESC]),          # Esc Esc: edit previous message
        (0x400000, 'Ctrl-C', [K.CONTROL, K.C]),
        # 2nd row ---------- answer prompts
        (0x003000, 'OK',     [K.ENTER]),                      # accept highlighted option
        (0x003000, 'Contin', ['continue\n']),
        (0x200030, 'Approv', ['/approvals\n']),               # change approval mode
        # 3rd row ---------- review work
        (0x002040, 'Diff',   ['/diff\n']),
        (0x002040, 'Review', ['/review\n']),
        (0x002040, 'Status', ['/status\n']),
        # 4th row ---------- sessions
        (0x101040, 'Compct', ['/compact\n']),
        (0x101040, 'Model',  ['/model\n']),
        (0x302000, 'New',    ['/new']),                       # review, then Enter
        # Encoder button --- big knob = stop
        (0x000000, '', [ESC]),
    ]
}
