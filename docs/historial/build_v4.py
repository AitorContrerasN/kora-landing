"""v4: estructura de la v3 con el texto de Kora (web publicada = v1) recuperado palabra por palabra.
Uso: build_v4.py v1.html v3.html salida.html"""
import re, sys
v1p, v3p, out = sys.argv[1:4]
L = open(v1p, encoding='utf-8').read().split('\n')
ln = lambda n: L[n - 1]
V3 = open(v3p, encoding='utf-8').read()

def entre(s, a, b, incluir_b=True):
    i = s.index(a); j = s.index(b, i)
    return s[i:j + (len(b) if incluir_b else 0)]

n = 0
def mas(etiqueta, titulo, html, extra=''):
    global n
    n += 1
    return (f'<button type="button" class="mas{extra}" data-modal="k-{n}">{etiqueta}</button>'
            f'<div id="k-{n}" class="modal-fuente" hidden data-titulo="{titulo}">{html}</div>')

def det(linea, etiqueta):
    """Contenido de un <details class="mas"><summary>etiqueta</summary><div class="texto">…</div></details> de la v1."""
    m = re.search(r'<details class="mas"><summary>' + re.escape(etiqueta) + r'</summary><div class="texto[^"]*">(.*?)</div></details>', linea)
    return m.group(1)

def centro(etq, h2, resto=''):
    return f'<div class="centro mb-8 lg:mb-12"><p class="etiqueta">{etq}</p><h2>{h2}</h2>{resto}</div>'

CTA = '<div class="cta-bloque"><a href="#contacto" class="boton boton-accion">Hablemos de tu oposición</a></div>'

head = '\n'.join(L[0:21])                                   # v1 tal cual
cabecera = entre(V3, '<a id="saltar"', '</div></header>')    # menú de la v3
portada = entre(V3, '<section class="contenedor portada-sec">', '</section>')  # portada aprobada en la v3

# Para quién: texto v1 (igual en v3) con su etiqueta
pq = entre(V3, '<section id="para-quien"', '</section>')
pq = pq.replace('<div class="centro mb-8 lg:mb-12"><h2>¿Es Kora para ti?</h2></div>', centro('Para quién', '¿Es Kora para ti?'))
assert 'Para quién' in pq

# Voces: tarjetas de la v3, textos de la v1
v = ln(48)
figs = re.findall(r'<blockquote[^>]*>(.*?)</blockquote><figcaption[^>]*><span class="block font-semibold">(.*?)</span>(.*?)</figcaption>', v)
destacados = ['«Se aprende a mirar la educación con otros ojos».',
              '«Acompañáis todo el proceso desde la cercanía, el respeto y la confianza».',
              '«No diría preparación. Diría hogar».']
tarj = ''
for i, (d, (full, quien, origen)) in enumerate(zip(destacados, figs)):
    tarj += (f'<figure class="resena"><span class="inicial" aria-hidden="true">{quien[0]}</span><blockquote>{d}</blockquote>'
             f'<figcaption><strong>{quien}</strong>{origen}</figcaption>'
             + mas('Leer la reseña', quien, f'<p class="cita-modal">{full}</p><p>{quien} · {origen}</p>') + '</figure>')
intro_voces = re.search(r'<h2>Quienes han recorrido este camino.</h2>(<p>.*?</p>)</div>', v).group(1)
voces = ('<section id="voces" class="bloque"><div class="contenedor">' + centro('Voces y experiencias', 'Quienes han recorrido este camino.', intro_voces)
         + f'<div class="resenas" role="region" aria-label="Reseñas" tabindex="0">{tarj}</div><div class="puntos" aria-hidden="true"><i></i><i></i><i></i></div>'
         '<!-- Pendiente de Kora: porcentaje de aprobadas y plazas, con fuente y periodo. -->' + CTA + '</div></section>')

# Próximo grupo: datos v1 exactos; plegables v1 en ventana; cuota v1 en ventana
g = ln(49)
dl = re.search(r'<dl class=.*?</dl>', g).group(0)
momentos = re.search(r'<p class="incluye">La cuota incluye:</p>(<div class="momentos">.*?</ul></div></div>)</div><div class="mt-7">', g).group(1)
grupo = ('<section id="grupo" class="salvia bloque"><div class="contenedor">' + centro('Próximo grupo', 'Empezamos en enero de 2027.')
         + '<div class="panel">' + dl
         + '<div class="mt-5 flex flex-col items-start border-t border-(--linea) pt-3 lg:flex-row lg:gap-10">'
         + mas('Ajuste de horario', 'Ajuste de horario', det(g, 'Ajuste de horario'))
         + mas('Más allá de las sesiones presenciales', 'Más allá de las sesiones presenciales', det(g, 'Más allá de las sesiones presenciales'))
         + '</div><!-- Pendiente de Kora: número de plazas. --></div>'
         '<div class="cuota mt-4"><p class="precio"><span>200 €</span> al mes.</p>'
         + mas('Qué incluye la cuota', 'Qué incluye la cuota', '<p class="incluye">La cuota incluye:</p>' + momentos, ' mas-claro')
         + '</div>' + CTA + '</div></section>')

# Nosotras: textos v1, más las dos frases de la portada; trayectoria completa y relato en ventana
nos = ln(42)
intro_nos = re.search(r'<h2>Hay historias que no empiezan de cero.</h2>(<p>.*?</p><p>.*?</p>)</div>', nos).group(1)
frases_portada = re.search(r'(<p class="mt-5[^"]*">Una preparación.*?</p>)(<p class="donde">.*?</p>)', ln(33))
p1 = re.sub(r'<p class="[^"]*">', '<p>', frases_portada.group(1))
p2 = frases_portada.group(2).replace('class="donde"', 'class="donde-nos"')
botones = re.findall(r'<button type="button" id="n(\d)b"[^>]*>(.*?)<small>(.*?)</small></button>', nos)
paneles = re.findall(r'<div class="panel" id="n\d" role="region" aria-labelledby="n\db"><h3>(.*?)</h3><div class="texto">(.*?)</div></div>', nos)
vista = {'1', '4', '6', '0'}  # 9,7 y 10 · +12 años · 6 años · 2008
orden = ['1', '4', '6', '0']
hitos = ''.join(f'<li><strong>{b[1]}</strong><span>{b[2]}</span></li>' for k in orden for b in botones if b[0] == k)
tray = ''.join(f'<p class="hito-et"><strong>{b[1]}</strong> {b[2]}</p><h3>{h}</h3>{t}' for b, (h, t) in zip(botones, paneles))
relato = re.search(r'<div class="relato">(.*?)</div>', nos).group(1)
relato = re.sub(r'<img[^>]*>', '', relato).replace('class="antes"', 'class="relato-p"').replace('class="ahora"', 'class="relato-p"')
nosotras = ('<section id="nosotras" class="arena bloque"><div class="contenedor">' + centro('Nosotras', 'Hay historias que no empiezan de cero.', intro_nos + p1 + p2)
            + '<!-- Pendiente de Kora: nombres y foto de las dos maestras. -->'
            + f'<ul class="hitos">{hitos}</ul>' + mas('Toda nuestra trayectoria', 'Toda nuestra trayectoria', tray + relato, ' mt-6') + '</div></section>')

# Preparación: textos v1; «Cómo organizamos la formación» en ventana; pestañas de la v3 (texto v1)
prep = ln(43)
intro_prep = re.search(r'<h2>De la escuela real a tu oposición.</h2>(<p>.*?</p>)', prep).group(1)
pest_prep = entre(V3, '<div class="pest" data-pestanas style="--n:7">', '</section>')
preparacion = ('<section id="preparacion" class="bloque"><div class="contenedor">'
               + centro('Nuestra manera de preparar', 'De la escuela real a tu oposición.', intro_prep + mas('Cómo organizamos la formación', 'Cómo organizamos la formación', det(prep, 'Cómo organizamos la formación')))
               + pest_prep)

# Nuestro manifiesto (con la cita de la portada v1 y Tribu como pestaña): v3 con etiqueta y título v1
mir = entre(V3, '<section id="mirada"', '</section>')
mir = mir.replace('<div class="centro mb-8 lg:mb-12"><h2>Nuestra manera de entender la educación.</h2>',
                  '<div class="centro mb-8 lg:mb-12"><p class="etiqueta">Nuestro manifiesto</p><h2>Preparar una oposición. Construir una mirada.</h2>')
assert 'Nuestro manifiesto' in mir

# Preguntas: las 10 de la v1, palabra por palabra; primero las prácticas
faq = ln(50)
items = re.findall(r'(<details class="border-t border-\(--linea\)"><summary[^>]*>(.*?)<span aria-hidden="true" class="signo"></span></summary>.*?</details>)', faq)
F = {q: html for html, q in items}
orden_q = ['¿La preparación es presencial u online?', '¿Cuántas horas presenciales incluye la preparación?', '¿Puedo preparar con vosotras si nunca he opositado?',
           '¿La preparación es individual o grupal?', '¿Necesito tener una programación elaborada?', '¿Todas tendremos la misma programación?',
           '¿Tengo que compartir vuestro enfoque pedagógico?', '¿El enfoque de la preparación será de escuela viva y activa?',
           '¿Trabajáis todas las pruebas de la oposición?', '¿Proporcionáis temario propio?']
assert sorted(orden_q) == sorted(F), set(F) ^ set(orden_q)
preguntas = ('<section id="preguntas" class="bloque"><div class="contenedor">' + centro('Preguntas frecuentes', 'Antes de decidirte.')
             + '<!-- Pendiente de Kora: respuestas a las dudas de compra (plazas, matrícula o permanencia, coste total, incorporación tardía, lengua, convocatoria, cómo se reserva). -->'
             + '<div class="max-w-[860px] border-b border-(--linea)">' + ''.join(F[q] for q in orden_q) + '</div>' + CTA + '</div></section>')

# Contacto: estructura v3, textos v1
c = entre(V3, '<section id="contacto"', '</section>')
c_intro_v1 = re.search(r'<p class="etiqueta">Contacto</p>(<h2 >.*?</h2><div class="mt-4 texto">.*?</div>)<div class="directo">', ln(51)).group(1).replace('<h2 >', '<h2>')
c = re.sub(r'<div class="c-intro">.*?</div>\n', lambda m: f'<div class="c-intro"><p class="etiqueta">Contacto</p>{c_intro_v1}</div>\n', c, count=1, flags=re.S)
c = c.replace('<legend>¿En qué punto estás? <span class="font-normal">(opcional)</span></legend>', '<legend>¿En qué momento de la preparación estás? <span class="font-normal">(opcional)</span></legend>')
gracias_v1 = re.search(r'<p id="gracias"[^>]*>(.*?)</p>', ln(62)).group(1)
c = re.sub(r'(<div id="gracias"[^>]*>).*?(</div></div>)', lambda m: m.group(1) + f'<p>{gracias_v1}</p>' + m.group(2), c, count=1, flags=re.S)
c = c.replace('<p>¿Prefieres escribirnos directamente?</p>', '<p>También puedes escribirnos directamente:</p>')
assert 'Hablemos. Nos gustaría conocerte.' in c and 'También puedes escribirnos directamente:' in c and gracias_v1 in c

cierre = entre(V3, '<section class="bloque text-center">', '</section>')
pie = '\n'.join(L[64:68])
cola = V3[V3.index('<dialog id="modal"'):]

html = '\n'.join([head, cabecera, '<main id="contenido" tabindex="-1">', portada, pq, voces, grupo, nosotras, preparacion, mir, preguntas, c, cierre, '</main>', pie, cola])
open(out, 'w', encoding='utf-8').write(html)
print('ventanas nuevas', n, 'bytes', len(html.encode()))
