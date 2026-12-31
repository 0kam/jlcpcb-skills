"""Run from the repository root with Python 3 and Markdown installed."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import markdown

site = Path('_site')
site.mkdir(exist_ok=True)
skill = Path('skills/jlcpcb-order')
files = [skill / 'SKILL.md', *sorted(skill.glob('references/*.md'))]
with ZipFile(site / 'jlcpcb-order.zip', 'w', ZIP_DEFLATED) as z:
    for f in files + [skill / 'scripts/jlc_lookup.py']:
        z.write(f, f.relative_to(skill.parent))
text = 'Use these notes as a checklist. No scripts bundled. Check stock manually.\n'
for f in files:
    text += f'\n## {f.relative_to(skill)}\n\n{f.read_text(encoding="utf8")}\n'
(site / 'jlcpcb-order.txt').write_text(text, encoding='utf8')

for lang, filename, alternate, label, title, copy, done in [
    ('en', 'index', 'ja', '日本語', 'Your first PCB with KiCad', 'Copy', 'Copied'),
    ('ja', 'ja', 'index', 'English', 'KiCad で初めての基板を作る', 'コピー', 'コピー済み')
]:
    body = markdown.markdown(Path(f'docs/{lang}.md').read_text(encoding='utf8'),
                             extensions=['fenced_code', 'attr_list'])
    template = Path('docs/template.html').read_text(encoding='utf8')
    page = template.format(lang=lang, title=title, alternate=alternate, label=label,
                           copy=copy, done=done, body=body)
    (site / f'{filename}.html').write_text(page, encoding='utf8')
(site / 'guide.css').write_bytes(Path('docs/guide.css').read_bytes())
