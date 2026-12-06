"""Compose a site page from the skill template: python compose.py <site-dir> <spec.py>

The type layout is fixed (tools/layout.css): logo with the 4 mono nav links under it top-left,
outlined button top-right, 2-line headline top-left, three stats in a column top-right,
a short line bottom-right, a 2-line tagline bottom-left.
A spec only supplies copy and colours:
  TITLE, BG, INK, MARK, CONFIG (js object text), COPY (dict), optional CSS_EXTRA and HTML_EXTRA.
COPY keys: logo, links[4], btn, h1 (2 lines, \n), stats[3] of (value, label; label may hold \n), h2 (<br> allowed), tag (<br> allowed)."""
import re, sys, runpy, pathlib

root = pathlib.Path(__file__).resolve().parent
site = pathlib.Path(sys.argv[1])
spec = runpy.run_path(sys.argv[2])
tpl = next(p for p in (root.parent / 'template/index.html', root.parent / 'skill/template/index.html') if p.exists())
t = tpl.read_text(encoding='utf-8')
c = spec['COPY']

BASE = (".ui{position:fixed;inset:0;z-index:2;pointer-events:none}\n"
        ".ui a{pointer-events:auto}\n"
        ".ui>*{position:absolute}\n")
css = BASE + root.joinpath('layout.css').read_text(encoding='utf-8') + spec.get('CSS_EXTRA', '')

assert len(c['links']) == 4 and len(c['stats']) == 3
html = ['  <a class="logo" href="#">%s</a>' % c['logo'],
        '  <nav class="links">'] + ['    <a href="#">%s</a>' % l for l in c['links']] + ['  </nav>',
        '  <a class="btn" href="#">%s</a>' % c['btn'], '',
        '  <h1 class="h h1">%s</h1>' % c['h1'], '']
for i, (v, l) in enumerate(c['stats'], 1):
    html.append('  <div class="stat s%d"><i></i><div><b>%s</b><span>%s</span></div></div>' % (i, v, l))
html += ['', '  <p class="h h2">%s</p>' % c['h2'], '  <p class="tag">%s</p>' % c['tag']]
html.append(spec.get('HTML_EXTRA', ''))
HTML = '\n'.join(html)

t = re.sub(r'<title>.*?</title>', lambda m: '<title>%s</title>' % spec['TITLE'], t, 1, flags=re.S)
t = re.sub(r'/\* Type layer \*/.*?</style>', lambda m: '/* Type layer */\n' + css + '\n</style>', t, 1, flags=re.S)
t = re.sub(r'window\.CONFIG = \{.*?\n\};', lambda m: 'window.CONFIG = {\n' + spec['CONFIG'] + '\n};', t, 1, flags=re.S)
t = re.sub(r'<div class="ui" id="ui">.*?</div>\n\n<script>',
           lambda m: '<div class="ui" id="ui">\n' + HTML +
           '\n  <p class="note" id="note" hidden>Model unavailable.</p>\n</div>\n\n<script>', t, 1, flags=re.S)
t = re.sub(r'(:root\{--bg:)[^;]*;--ink:[^;]*;--mark:[^;]*;',
           lambda m: m.group(1) + spec['BG'] + ';--ink:' + spec['INK'] + ';--mark:' + spec['MARK'] + ';', t, 1)
site.mkdir(parents=True, exist_ok=True)
(site / 'index.html').write_text(t, encoding='utf-8')
print('wrote', site / 'index.html', len(t))
