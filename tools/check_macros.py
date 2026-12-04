"""Sanity-check every macros/*.py on your computer before copying to the board.

Run:  python3 tools/check_macros.py
Loads each macro file with fake adafruit_hid modules and checks the shape
code.py expects: app = {'name': str, 'macros': [(color, label, sequence), ...]}
with at most 13 entries (12 keys + encoder button).
"""
import glob
import os
import runpy
import sys
import types


class _AnyCode(type):
    def __getattr__(cls, name: str) -> int:  # Keycode.ANYTHING -> some int
        return abs(hash(name)) % 200 + 1


def _install_fake_hid() -> None:
    pkg = types.ModuleType('adafruit_hid')
    sys.modules['adafruit_hid'] = pkg
    for mod, cls in (('keycode', 'Keycode'),
                     ('consumer_control_code', 'ConsumerControlCode'),
                     ('mouse', 'Mouse')):
        m = types.ModuleType(f'adafruit_hid.{mod}')
        setattr(m, cls, _AnyCode(cls, (), {}))
        sys.modules[f'adafruit_hid.{mod}'] = m


def check(path: str) -> str:
    app = runpy.run_path(path)['app']
    macros = app['macros']
    assert isinstance(app['name'], str), 'name must be a string'
    assert len(macros) <= 13, f'{len(macros)} macros (max 13)'
    for t in macros:
        assert len(t) == 3, f'entry needs (color, label, sequence): {t!r}'
        assert isinstance(t[0], int) and isinstance(t[1], str), f'bad color/label: {t!r}'
        # str sequences are fine: code.py iterates and types each character
        assert isinstance(t[2], (list, str)), f'sequence must be list or str: {t!r}'
    return app['name']


def main() -> int:
    _install_fake_hid()
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'macros')
    failures = 0
    for f in sorted(glob.glob(os.path.join(root, '*.py'))):
        try:
            print(f'ok   {os.path.basename(f):26} {check(f)}')
        except Exception as err:  # report every broken file, not just the first
            failures += 1
            print(f'FAIL {os.path.basename(f):26} {err!r}')
    return failures


if __name__ == '__main__':
    sys.exit(main())
