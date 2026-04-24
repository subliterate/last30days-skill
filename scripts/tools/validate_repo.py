#!/usr/bin/env python3
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REQUIRED = [
    'README.md',
    'SKILL.md',
    'CLAUDE.md',
    'gemini-extension.json',
    '.claude-plugin/plugin.json',
    'scripts/last30days.py',
    'scripts/store.py',
    'scripts/watchlist.py',
    'tests/test_smoke.py',
]

for rel in REQUIRED:
    path = ROOT / rel
    if not path.exists():
        print(f'missing required path: {rel}', file=sys.stderr)
        raise SystemExit(1)

py_files = [
    str(path.relative_to(ROOT))
    for path in sorted((ROOT / 'scripts').rglob('*.py'))
    if 'tools/validate_repo.py' not in str(path)
]
subprocess.run([sys.executable, '-m', 'py_compile', *py_files], cwd=ROOT, check=True)
print('validation_ok')
