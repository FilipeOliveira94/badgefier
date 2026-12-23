"""Scaffold a new interactive lesson.

Usage: python3 tools/new_lesson.py <lesson-id> <platform> "Title"
Creates content/lessons/<id>/lesson.json and lesson.js from the template in docs/LESSONS.md.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if len(sys.argv) < 4:
    sys.exit(__doc__)
lid, platform, title = sys.argv[1], sys.argv[2], sys.argv[3]
if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', lid):
    sys.exit('lesson id: lowercase letters, digits and single hyphens')
platforms = {p['id'] for p in json.load(open(os.path.join(ROOT, 'content', 'platforms.json')))}
if platform not in platforms:
    sys.exit(f'platform must be one of {sorted(platforms)}')
d = os.path.join(ROOT, 'content', 'lessons', lid)
if os.path.exists(d):
    sys.exit(f'{d} already exists')
os.makedirs(d)
json.dump({
    'title': title, 'platform': platform,
    'summary': 'One sentence: what the learner changes and what they watch happen.',
    'tags': ['TODO-doc-tag'],
    'verified': __import__('datetime').date.today().strftime('%Y-%m'),
    'challenges': [
        {'id': 'max-level', 'auto': True, 'text': 'Reach the trap state in the simulation (ticks itself via ctx.reached).'},
        {'id': 'value-at-5', 'text': 'At level 5, what is the derived number?', 'answer': ['50'], 'why': 'Each level adds 10.'}
    ],
    'takeaways': ['The rule a question would test, with the **key term** in bold.', 'The trap or the contrast.']
}, open(os.path.join(d, 'lesson.json'), 'w'), indent=1, ensure_ascii=False)
open(os.path.join(d, 'lesson.js'), 'w').write(f"""Badgefier.lesson('{lid}', ctx => {{
  // 1. State: plain data the controls change
  let level = ctx.store.get('level', 3);

  // 2. Controls (left panel)
  ctx.panel.innerHTML = `<label><span>Level: <b id="lv"></b></span><input type="range" id="level" min="1" max="10" value="${{level}}"></label>
    <div class="stat" id="st"></div>`;

  // 3. Picture (right stage): an SVG redrawn on every update and on resize
  const fig = ctx.fig(340);
  fig.label('Describe what the picture shows for screen readers');

  // 4. One update() derives everything from state and redraws
  function update() {{
    level = +ctx.$('#level').value; ctx.store.set('level', level);
    ctx.$('#lv').textContent = level;
    ctx.$('#st').innerHTML = `<div><b>${{level * 10}}</b><span>a derived number</span></div>`;
    ctx.say(`Explain the consequence of level ${{level}} in one or two sentences.`);
    if (level === 10) ctx.reached('max-level');   // auto objective: id must match lesson.json
    fig.draw((w, h, c) => `<rect x="20" y="20" width="${{(w - 40) * level / 10}}" height="40" rx="6" fill="${{c.acc}}"/>`);
  }}
  ctx.panel.addEventListener('input', update);
  update();
}});
""")
print(f'created {d}; edit lesson.json (tags!) and lesson.js, then run python3 build.py')
print(f'to see it: cd web && npm run dev, then http://localhost:4321/lessons/{lid}/ (tests: docs/LESSONS.md, "Test a lesson")')
