"""Compara el texto visible de la web publicada (live.html) con la v3 (v3.html).
Unidad de comparación: cada bloque de texto (párrafo, título, elemento de lista, etiqueta...).
Clasifica cada bloque como igual, recortado/editado, eliminado o nuevo."""
import re, sys, json, difflib
from html.parser import HTMLParser

BLOQUES = {'p', 'h1', 'h2', 'h3', 'li', 'summary', 'button', 'dt', 'dd', 'blockquote', 'label', 'legend', 'figcaption', 'a', 'small', 'strong', 'span'}
HOJA = {'p', 'h1', 'h2', 'h3', 'li', 'summary', 'button', 'dt', 'dd', 'blockquote', 'label', 'legend', 'figcaption'}

class T(HTMLParser):
    def __init__(s):
        super().__init__(); s.pila = []; s.out = []; s.buf = []; s.skip = 0
    def handle_starttag(s, tag, a):
        if tag in ('script', 'style', 'head', 'template'): s.skip += 1
        if tag in HOJA:
            s.flush(); s.pila.append(tag)
    def handle_endtag(s, tag):
        if tag in ('script', 'style', 'head', 'template'): s.skip -= 1
        if tag in HOJA:
            s.flush()
            if s.pila: s.pila.pop()
    def handle_data(s, d):
        if s.skip <= 0: s.buf.append(d)
    def flush(s):
        t = re.sub(r'\s+', ' ', ''.join(s.buf)).strip()
        if t: s.out.append(t)
        s.buf = []

def bloques(path):
    h = open(path, encoding='utf-8').read()
    h = re.sub(r'<!--.*?-->', '', h, flags=re.S)
    # título y metadatos aparte
    t = T(); t.feed(h); t.flush()
    vistos, res = set(), []
    for b in t.out:
        if b not in vistos and len(b) > 1:
            vistos.add(b); res.append(b)
    return res

def norm(x): return re.sub(r'[«»"“”.,;:¡!¿?()\-–—·]', '', x.lower()).strip()

live, v3 = bloques(sys.argv[1]), bloques(sys.argv[2])
Ln, Vn = [norm(x) for x in live], [norm(x) for x in v3]
texto_live = ' '.join(Ln)

rep = {'live_total': len(live), 'v3_total': len(v3), 'live': [], 'v3': []}
for b, n in zip(live, Ln):
    if n in Vn: est = 'igual'
    else:
        best = max(Vn, key=lambda v: difflib.SequenceMatcher(None, n, v).ratio())
        r = difflib.SequenceMatcher(None, n, best).ratio()
        est = 'editado' if r >= .6 else 'eliminado'
        if est == 'eliminado' and any(n in v for v in Vn): est = 'fusionado'
    rep['live'].append((est, b))
for b, n in zip(v3, Vn):
    if n in Ln: est = 'igual'
    elif n and n in texto_live: est = 'recorte literal'
    else:
        best = max(Ln, key=lambda v: difflib.SequenceMatcher(None, n, v).ratio())
        r = difflib.SequenceMatcher(None, n, best).ratio()
        est = 'editado' if r >= .6 else 'nuevo'
        if est == 'nuevo' and any(v and v in n for v in Ln if len(v) > 25): est = 'fusión de textos de Kora'
    rep['v3'].append((est, b))
json.dump(rep, open('gap.json', 'w'), ensure_ascii=False, indent=1)
from collections import Counter
print('live', len(live), Counter(e for e, _ in rep['live']))
print('v3  ', len(v3), Counter(e for e, _ in rep['v3']))
pal = lambda lst, est: sum(len(b.split()) for e, b in lst if e in est)
print('palabras live', pal(rep['live'], {'igual', 'editado', 'eliminado', 'fusionado'}), 'eliminadas', pal(rep['live'], {'eliminado'}), 'editadas', pal(rep['live'], {'editado'}))
print('palabras v3', pal(rep['v3'], {'igual', 'editado', 'nuevo', 'recorte literal', 'fusión de textos de Kora'}), 'nuevas', pal(rep['v3'], {'nuevo'}), 'editadas', pal(rep['v3'], {'editado'}))
