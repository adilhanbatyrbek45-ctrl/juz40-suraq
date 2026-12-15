#!/usr/bin/env python3
"""Сұрақ базаларын шифрлау / ашу.

Сайттағы сұрақтар (data/**/xNN.js) репода тек шифрланған күйде сақталады: data/**/xNN.js.enc
(12 байт IV + AES-256-GCM, кілт = PBKDF2-SHA256(құпиясөз, 'juz40-suraq/v1', 310000)).
Ашық .js файлдар .gitignore арқылы ешқашан commit-ке кірмейді.

  JUZ40_PASS='...' python3 tools/crypt.py unlock   # .enc → .js (өңдеу, build.py, check.js үшін)
  JUZ40_PASS='...' python3 tools/crypt.py lock     # .js → .enc (commit алдында міндетті)
  JUZ40_PASS='...' python3 tools/crypt.py check    # құпиясөз дұрыс па

Құпиясөзді репоға ЖАЗБА. Оны пайдаланушы чатта береді.
"""
import os, re, sys, glob, hashlib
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
            open(f + '.enc', 'wb').write(enc(k, open(f, 'rb').read())); os.remove(f); n += 1
        if not os.path.exists(lockf): open(lockf, 'wb').write(enc(k, b'JUZ40-OK'))
        print(f'шифрланды: {n} файл')
    elif cmd == 'unlock':
        n = 0
        for f in banks('.js.enc'):
            open(f[:-4], 'wb').write(dec(k, open(f, 'rb').read())); n += 1
        print(f'ашылды: {n} файл (commit алдында міндетті түрде lock жаса)')
    else: print(__doc__)

if __name__ == '__main__': main()
