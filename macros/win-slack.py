# MACROPAD Hotkeys: Slack (Windows)

from adafruit_hid.keycode import Keycode

K = Keycode
CTL = K.CONTROL
CS = [K.CONTROL, K.SHIFT]

app = {
    'name' : 'Win Slack',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- navigation
        (0x300030, 'Jump',   [CTL, K.K]),            # quick switcher
        (0x300030, 'Unread', CS + [K.A]),            # all unreads
        (0x300030, 'Thread', CS + [K.T]),            # threads view
        # 2nd row ----------
        (0x300030, 'DMs',    CS + [K.K]),
        (0x300030, 'Mentn',  CS + [K.M]),            # mentions & reactions
        (0x300030, 'Search', [CTL, K.G]),
        # 3rd row ---------- messages
        (0x302000, 'Status', CS + [K.Y]),
        (0x302000, 'Upload', [CTL, K.U]),
        (0x302000, 'AllRd',  [K.SHIFT, K.ESCAPE]),   # mark all as read
        # 4th row ---------- huddles
        (0x003000, 'Huddle', CS + [K.H]),            # start/join huddle
        (0x400000, 'HMute',  CS + [K.SPACE]),        # toggle huddle mute
        (0x101010, 'Back',   [K.ALT, K.LEFT_ARROW]),
        # Encoder button --- next unread channel
        (0x000000, '', [K.ALT, K.SHIFT, K.DOWN_ARROW]),
    ]
}
