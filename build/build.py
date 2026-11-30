"""Rebuild the generated pages into ../dist.
Generated: services.html, about.html, contact.html, 404.html (from these scripts + common.py).
Hand-maintained: dist/index.html (the homepage is edited directly; see CLAUDE.md).
intro.py re-injects the intro block into dist/index.html (idempotent) — run it after editing the intro.
Usage: python3 build/build.py            (inner pages)
       python3 build/build.py --intro    (inner pages + re-inject intro into the homepage)"""
import runpy, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
for f in ['services.py', 'about.py', 'contact.py', 'p404.py'] + (['intro.py'] if '--intro' in sys.argv else []):
    runpy.run_path(str(HERE / f), run_name='__main__')
