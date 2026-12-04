# MACROPAD Hotkeys: Git / terminal snippets (any OS)
# Strings are typed out. A trailing '\n' presses Enter (runs it); safe,
# read-only commands auto-run, anything that changes history or the remote
# is typed WITHOUT Enter so you can review/edit first.

from adafruit_hid.keycode import Keycode

app = {
    'name' : 'Git',
    'macros' : [
        # COLOR    LABEL    KEY SEQUENCE
        # 1st row ---------- inspect (auto-run)
        (0x003000, 'Status', ['git status\n']),
        (0x003000, 'Diff',   ['git diff\n']),
        (0x003000, 'Log',    ['git log --oneline -15\n']),
        # 2nd row ---------- commit (typed, not run)
        (0x302000, 'AddP',   ['git add -p\n']),                         # interactive, safe to start
        (0x302000, 'Commit', ['git commit -m ""', Keycode.LEFT_ARROW]),  # cursor lands inside quotes
        (0x302000, 'Amend',  ['git commit --amend --no-edit']),
        # 3rd row ---------- sync
        (0x002040, 'Pull',   ['git pull\n']),
        (0x002040, 'Fetch',  ['git fetch --prune\n']),
        (0x400000, 'Push',   ['git push']),                             # review before Enter
        # 4th row ---------- branches / shell
        (0x200020, 'NewBr',  ['git switch -c ']),                       # type branch name
        (0x200020, 'PrevBr', ['git switch -\n']),
        (0x101010, 'Clear',  ['clear\n']),
        # Encoder button --- Ctrl+C to cancel whatever is running
        (0x000000, '', [Keycode.CONTROL, Keycode.C]),
    ]
}
