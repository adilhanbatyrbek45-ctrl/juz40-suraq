"""Информатика сұрақ банкі: data/wNN.js оқу/жазу."""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def path(w): return os.path.join(ROOT, 'data', f'w{w:02d}.js')

def load(w):
    s = open(path(w), encoding='utf8').read()
    m = re.search(r'QBANK\[\d+\]=(\{.*\});\s*$', s, re.S)
    return json.loads(m.group(1))

def save(w, bank):
    js = 'window.QBANK=window.QBANK||{};QBANK[%d]=' % w + json.dumps(bank, ensure_ascii=False, separators=(',', ':')) + ';\n'
    open(path(w), 'w', encoding='utf8').write(js)
