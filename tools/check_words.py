#!/usr/bin/env python3
"""Controlla words.js: esattamente 500 coppie, 1000 parole, nessun doppione. Uso: python3 tools/check_words.py"""
import json, re, sys, unicodedata, os
src = open(os.path.join(os.path.dirname(__file__), '..', 'words.js'), encoding='utf-8').read()
pairs = [json.loads('[' + m + ']') for m in re.findall(r'^\s*\[(".*?",\s*".*?",\s*"\w+",\s*[12])\],?\s*$', src, re.M)]
cats = set(re.findall(r'id:\s*"(\w+)"', src))
def norm(s):
    s = unicodedata.normalize('NFD', s.lower()); s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return ''.join(c for c in s if c.isalnum())
words = [norm(w) for p in pairs for w in p[:2]]
err = []
if len(pairs) != 500: err.append(f'coppie: {len(pairs)} (servono 500)')
if len(words) != 1000: err.append(f'parole: {len(words)} (servono 1000)')
dup = sorted({w for w in words if words.count(w) > 1})
if dup: err.append('doppioni: ' + ', '.join(dup))
bad = [p for p in pairs if p[2] not in cats]
if bad: err.append(f'categorie sconosciute: {bad}')
print(f'{len(pairs)} coppie, {len(set(words))} parole diverse, {sum(p[3] == 1 for p in pairs)} facili')
print('\n'.join(err) or 'OK ✅'); sys.exit(1 if err else 0)
