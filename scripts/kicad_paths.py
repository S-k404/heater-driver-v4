"""Where KiCad's stock libraries are: an environment variable first, then the usual install places."""
import os

_SHARE = ('/usr/share/kicad/', '/usr/local/share/kicad/',
          '/Applications/KiCad/KiCad.app/Contents/SharedSupport/')

def lib_dir(kind):
    """kind is 'footprints' or 'symbols'; returns the directory with a trailing slash"""
    one = kind[:-1].upper()
    names = ['KICAD_%s_DIR' % one] + ['KICAD%d_%s_DIR' % (v, one) for v in (10, 9, 8)]
    for d in [os.environ.get(n) for n in names] + [s + kind for s in _SHARE]:
        if d and os.path.isdir(d):
            return os.path.join(d, '')
    raise SystemExit('KiCad %s not found: set KICAD_%s_DIR' % (kind, one))
