"""List content whose verified date is older than N months (default 6).

Usage: python3 tools/stale_report.py [months]
Checks docs (front matter `verified:`), lessons (`verified`) and exam files (`VERIFIED`).
Items with no date are listed as "never".
"""
import datetime, glob, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
months = int(sys.argv[1]) if len(sys.argv) > 1 else 6
today = datetime.date.today()
limit = today.year * 12 + today.month - months


def age(ym):
    if not ym:
        return None
    y, m = map(int, ym.split('-')[:2])
    return y * 12 + m


rows = []
for p in glob.glob(os.path.join(ROOT, 'content/docs/**/*.md'), recursive=True):
    m = re.search(r'^verified:\s*(\S+)', open(p).read(), re.M)
    rows.append(('doc', os.path.relpath(p, ROOT), m and m.group(1)))
for p in glob.glob(os.path.join(ROOT, 'content/lessons/*/lesson.json')):
    rows.append(('lesson', os.path.relpath(p, ROOT), json.load(open(p)).get('verified')))
for p in glob.glob(os.path.join(ROOT, 'content/tracks/*/exams/e*.py')):
    m = re.search(r'^VERIFIED\s*=\s*["\'](\S+?)["\']', open(p).read(), re.M)
    rows.append(('exam', os.path.relpath(p, ROOT), m and m.group(1)))

stale = [r for r in rows if age(r[2]) is None or age(r[2]) <= limit]
print(f'{len(rows)} items checked, {len(stale)} older than {months} months')
for kind, path, ym in sorted(stale, key=lambda r: (r[2] or '', r[1])):
    print(f'  {ym or "never":8} {kind:7} {path}')
