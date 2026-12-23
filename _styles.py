"""Keep the static fallback and Quarto on the same CSS-compatible SCSS."""
from pathlib import Path
Path('styles.css').write_bytes(Path('styles.scss').read_bytes())
