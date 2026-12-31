"""Run from the repository root with Python 3 and Markdown installed."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import markdown

site = Path('_site')
site.mkdir(exist_ok=True)
skills = ('kicad-design', 'kicad-review', 'jlcpcb-order')
for name in skills:
    skill = Path('skills') / name
    files = [skill / 'SKILL.md', *sorted(skill.glob('references/*.md'))]
    scripts = sorted(skill.glob('scripts/*.py')) + sorted(skill.glob('scripts/*.json')) + sorted(skill.glob('scripts/*.c'))
    with ZipFile(site / f'{name}.zip', 'w', ZIP_DEFLATED) as z:
        for f in files + scripts:
            z.write(f, f.relative_to(skill.parent))
    text = 'Use these instructions in the user’s language. No scripts bundled.\n'
    for f in files:
        text += f'\n## {f.relative_to(skill)}\n\n{f.read_text(encoding="utf8")}\n'
    (site / f'{name}.txt').write_text(text, encoding='utf8')

with ZipFile(site / 'kicad-starter.zip', 'w', ZIP_DEFLATED) as starter:
    starter.write('docs/START.md', 'my-pcb/START.md')
    starter.write('README.md', 'my-pcb/README.md')
    for name in skills:
        with ZipFile(site / f'{name}.zip') as package:
            for entry in package.namelist():
                for parent in ('.claude', '.agents'):
                    starter.writestr(f'my-pcb/{parent}/skills/{entry}', package.read(entry))

for image in ('led-top.png', 'led-angle.png', 'led-bar.png', 'sensor-top.png', 'sensor-bottom.png'):
    (site / image).write_bytes((Path('docs') / image).read_bytes())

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
