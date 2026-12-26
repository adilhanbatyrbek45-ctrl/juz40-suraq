#!/usr/bin/env python3
"""Сұрақ базаларын шифрлау / ашу.

Сайттағы сұрақтар (data/**/xNN.js) репода тек шифрланған күйде сақталады: data/**/xNN.js.enc
(12 байт IV + AES-256-GCM, кілт = PBKDF2-SHA256(құпиясөз, 'juz40-suraq/v1', 310000)).
Ашық .js файлдар .gitignore арқылы ешқашан commit-ке кірмейді.

  JUZ40_PASS='...' python3 tools/crypt.py unlock   # .enc → .js (өңдеу, build.py, check.js үшін)
  JUZ40_PASS='...' python3 tools/crypt.py lock     # .js → .enc (commit алдында міндетті)
  JUZ40_PASS='...' python3 tools/crypt.py packs    # тек онлайн тест пакеттерін қайта жасау (.enc-тен)
  JUZ40_PASS='...' python3 tools/crypt.py check    # құпиясөз дұрыс па

Онлайн тест (test.html): data/q/xNN.bin — сол базалар, бірақ ӘР СҰРАҚ өз кілтімен шифрланған
(кілт = HMAC(негізгі кілт, 'q:'+id) алғашқы 9 байты). Тест сілтемесінде тек сол тесттің сұрақ
кілттері болады, сондықтан оқушы базаның қалғанын аша алмайды. lock оларды өзі жаңартады.

Құпиясөзді репоға ЖАЗБА. Оны пайдаланушы чатта береді.
"""
import os, re, sys, glob, hashlib, hmac, json, struct
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALT, ITER = b'juz40-suraq/v1', 310000
BANK = re.compile(r'^[a-z]\d{2}\.js$')          # w01.js, h05.js, m12.js, s03.js …

def key():
    pw = os.environ.get('JUZ40_PASS')
    if not pw: sys.exit('JUZ40_PASS орнатылмаған')
    return hashlib.pbkdf2_hmac('sha256', pw.encode(), SALT, ITER, 32)

def banks(ext):
    for f in glob.glob(os.path.join(ROOT, 'data', '**', '*' + ext), recursive=True):
        name = os.path.basename(f)[:-len(ext) + 3] if ext == '.js.enc' else os.path.basename(f)
        if BANK.match(name): yield f

def enc(k, data):
    iv = os.urandom(12); return iv + AESGCM(k).encrypt(iv, data, None)

def dec(k, blob): return AESGCM(k).decrypt(blob[:12], blob[12:], None)

def qkey(k, qid): return hmac.new(k, b'q:' + qid.encode(), hashlib.sha256).digest()[:9]

def pack(k, name, src):
    """data/q/xNN.bin: 'JZQ1' u16 саны, [деңгей<<14|нөмір u16, орны u32, ұзындығы u32]…, сосын 12 байт IV + AES-GCM (JSON)"""
    txt = src.decode('utf-8')
    m = re.search(r'QBANK\[[^\]]+\]\s*=\s*', txt)
    items = json.JSONDecoder().raw_decode(txt, m.end())[0]['items']
    idx, body, off = b'', b'', 6 + 10 * len(items)
    for it in items:
        L, n = re.fullmatch(r'[A-Z]\d\d-([ABC])-(\d{3,4})', it['id']).groups()
        pt = json.dumps({x: v for x, v in it.items() if x not in ('s', 'g', 'tn')}, ensure_ascii=False, separators=(',', ':')).encode()
        ak = hashlib.sha256(qkey(k, it['id']) + b'juz40q').digest()
        iv = hmac.new(ak, pt, hashlib.sha256).digest()[:12]          # мазмұнға тәуелді: өзгермеген сұрақ файлды өзгертпейді
        ct = iv + AESGCM(ak).encrypt(iv, pt, None)
        idx += struct.pack('>HII', 'ABC'.index(L) << 14 | int(n), off + len(body), len(ct)); body += ct
    out, f = b'JZQ1' + struct.pack('>H', len(items)) + idx + body, os.path.join(ROOT, 'data', 'q', name + '.bin')
    os.makedirs(os.path.dirname(f), exist_ok=True)
    if not os.path.exists(f) or open(f, 'rb').read() != out: open(f, 'wb').write(out); return 1
    return 0

def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else ''
    k = key()
    lockf = os.path.join(ROOT, 'data', 'lock.js.enc')
    if cmd == 'check':
        print('✓ құпиясөз дұрыс' if dec(k, open(lockf, 'rb').read()) == b'JUZ40-OK' else '✗'); return
    if os.path.exists(lockf):
        try: dec(k, open(lockf, 'rb').read())
        except Exception: sys.exit('✗ Құпиясөз қате')
    if cmd == 'lock':
        n = 0
        for f in banks('.js'):
            src = open(f, 'rb').read(); pack(k, os.path.basename(f)[:-3], src)
            open(f + '.enc', 'wb').write(enc(k, src)); os.remove(f); n += 1
        if not os.path.exists(lockf): open(lockf, 'wb').write(enc(k, b'JUZ40-OK'))
        print(f'шифрланды: {n} файл')
    elif cmd == 'unlock':
        n = 0
        for f in banks('.js.enc'):
            open(f[:-4], 'wb').write(dec(k, open(f, 'rb').read())); n += 1
        print(f'ашылды: {n} файл (commit алдында міндетті түрде lock жаса)')
    elif cmd == 'packs':
        n = sum(pack(k, os.path.basename(f)[:-7], dec(k, open(f, 'rb').read())) for f in banks('.js.enc'))
        print(f'тест пакеттері жаңарды: {n}')
    else: print(__doc__)

if __name__ == '__main__': main()
