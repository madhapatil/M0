import sys
from pathlib import Path

# Broken import if PYTHONPATH is not set exactly like build.sh expects.
try:
    from api.shipping import calculate_quote
except Exception:
    from src.api.shipping import calculate_quote

order = sys.argv[1] if len(sys.argv) > 1 else 'sample'
out = Path('build') / f'label-{order}.txt'
out.parent.mkdir(exist_ok=True)
out.write_text(str(calculate_quote('95125', 123.45, 0.42)))
print(out)
