"""Keep root GitHub Pages snapshots in sync with a full Quarto render."""
from pathlib import Path
for page in Path('_site').rglob('*.html'):
    target = page.relative_to('_site')
    if not target.with_suffix('.qmd').is_file():
        continue
    html = page.read_text()
    if not html.lstrip().lower().startswith('<!doctype'):
        html = '<!doctype html>\n' + html
    html = html.replace('Chandan_CV Raff.pdf', 'Chandan_CV%20Raff.pdf')
    page.write_text(html)
    target.write_text(html)
