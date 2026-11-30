"""Rebuild index.html from template.html, embedding images/ as base64.  Usage: python3 build.py"""
import base64, pathlib, re
root = pathlib.Path(__file__).resolve().parent
t = (root / 'template.html').read_text(encoding='utf-8')
def emb(m):
    b = base64.b64encode((root / 'images' / f'{m.group(1)}.jpg').read_bytes()).decode()
    return 'data:image/jpeg;base64,' + b
t = re.sub(r'\{\{IMG:([a-z0-9-]+)\}\}', emb, t)
assert '{{' not in t
(root / 'index.html').write_text(t, encoding='utf-8')
print('index.html rebuilt', len(t)//1024, 'KB')
