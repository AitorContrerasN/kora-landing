"""v3 de index.html sobre la v2: portada reducida (propuesta 2), sin etiquetas pequeñas,
títulos que se explican solos, Voces con tarjetas, «leer más» en ventana a pantalla completa."""
import re, sys
p = sys.argv[1]
s = open(p, encoding='utf-8').read()

def rep(old, new, count=1):
    global s
    assert s.count(old) == count, (s.count(old), old[:70])
    s = s.replace(old, new)

# ---------- portada: propuesta 2 (lema + una línea de datos + botón) ----------
a = s.index('<section class="contenedor pt-7 pb-12 lg:pt-20 lg:pb-24"><div class="portada">')
b = s.index('</section>', a) + len('</section>')
s = s[:a] + '''<section class="contenedor portada-sec"><div class="portada">
<div class="p-texto"><h1>La plaza es la meta. <span class="block text-oliva">La pedagogía, el camino.</span></h1>
<p class="linea-datos">Oposiciones de Infantil en Petrer<strong>Enero 2027 · martes · 200 € al mes</strong></p>
<div class="acciones"><a id="cta-portada" href="#contacto" class="boton boton-accion">Hablemos de tu oposición</a></div></div>
<div class="p-marca" aria-hidden="true"><img src="isotipo.svg" alt="" width="160" height="160"></div>
</div></section>''' + s[b:]

# ---------- fuera las etiquetas pequeñas; títulos que se explican solos ----------
s = re.sub(r'<p class="etiqueta">[^<]*</p>', '', s)
assert 'class="etiqueta"' not in s
rep('<h2>Empezamos en enero de 2027.</h2>', '<h2>Próximo grupo: enero de 2027.</h2>')
rep('<h2>Formación pedagógica y todas las pruebas de la oposición.</h2>', '<h2>Cómo preparamos cada prueba de la oposición.</h2>')
rep('<h2>Preparar una oposición. Construir una mirada.</h2>', '<h2>Nuestra manera de entender la educación.</h2>')
rep('<h2>Antes de decidirte.</h2>', '<h2>Preguntas frecuentes.</h2>')

# ---------- Nosotras: menos texto, rótulos cortos ----------
rep('<p>Somos dos amigas, maestras, ponentes y formadoras de docentes. Kora nace de una trayectoria compartida que comenzó mucho antes de este proyecto.</p>',
    '<p>Dos amigas, maestras, ponentes y formadoras de docentes.</p>')
for old, new in [('Nuestras notas como opositoras.', 'Nuestras notas'),
                 ('Formando a docentes en centros, CEFIRE, jornadas y congresos.', 'Formando docentes'),
                 ('Acompañando a opositoras, en el caso de una de nosotras.', 'Preparando oposiciones'),
                 ('El año en que preparamos juntas nuestras oposiciones.', 'Opositamos juntas')]:
    rep(f'<span>{old}</span>', f'<span>{new}</span>')

# ---------- Voces: tarjetas con frase destacada; reseña completa en ventana ----------
a = s.index('<section id="voces" class="bloque">')
b = s.index('</section>', a) + len('</section>')
figs = re.findall(r'<blockquote[^>]*>(.*?)</blockquote><figcaption[^>]*><span class="block font-semibold">(.*?)</span>(.*?)</figcaption>', s[a:b])
assert len(figs) == 3, figs
destacados = ['«Se aprende a mirar la educación con otros ojos».',
              '«Acompañáis todo el proceso desde la cercanía, el respeto y la confianza».',
              '«No diría preparación. Diría hogar».']
for d, (full, *_) in zip(destacados, figs):
    nucleo = d.strip('«».').replace('No diría preparación. Diría hogar', 'no diría preparación. Diría hogar')
    assert nucleo.lower()[:25] in full.lower(), (d, full)
tarjetas = ''
for i, (d, (full, quien, origen)) in enumerate(zip(destacados, figs)):
    tarjetas += (f'<figure class="resena"><span class="inicial" aria-hidden="true">{quien[0]}</span>'
                 f'<blockquote>{d}</blockquote>'
                 f'<figcaption><strong>{quien}</strong>Reseña en Google</figcaption>'
                 f'<button type="button" class="mas" data-modal="resena-{i}">Leer la reseña</button>'
                 f'<div id="resena-{i}" class="modal-fuente" hidden data-titulo="{quien}"><p class="cita-modal">{full}</p><p>{origen}</p></div></figure>')
voces = ('<section id="voces" class="bloque"><div class="contenedor"><div class="centro mb-8 lg:mb-12"><h2>Opiniones de opositoras que hemos acompañado.</h2>'
         '<p>Reseñas de Google de opositoras que preparó una de nosotras.</p></div>'
         f'<div class="resenas" role="region" aria-label="Reseñas" tabindex="0">{tarjetas}</div>'
         '<div class="puntos" aria-hidden="true"><i></i><i></i><i></i></div>'
         '<!-- Pendiente de Kora: porcentaje de aprobadas y plazas, con fuente y periodo. No publicar hasta tenerlo. -->'
         '<div class="cta-bloque"><a href="#contacto" class="boton boton-accion">Hablemos de tu oposición</a></div></div></section>')
s = s[:a] + voces + s[b:]

# ---------- «Leer más» → botón + ventana a pantalla completa ----------
n = 0
def a_modal(m):
    global n
    etiqueta, contenido = m.group(2), m.group(4)
    previo = s_actual[:m.start()]
    titulo = etiqueta
    if etiqueta == 'Leer en detalle':
        h = re.findall(r'<h3>(.*?)</h3>', previo)
        titulo = h[-1]
    n += 1
    extra = ' mt-6' if m.group(1) else ''
    return (f'<button type="button" class="mas{extra}" data-modal="mas-{n}">{etiqueta}</button>'
            f'<div id="mas-{n}" class="modal-fuente" hidden data-titulo="{titulo}">{contenido}</div>')
patron = re.compile(r'<details class="mas( mt-6)?"><summary>(.*?)</summary><div class="(texto[^"]*)">(.*?)</div></details>', re.S)
s_actual = s
s = patron.sub(a_modal, s)
assert '<details class="mas' not in s, 'quedan desplegables'
print('ventanas', n)

# ---------- la ventana ----------
rep('<div id="barra"', '''<dialog id="modal" class="modal" aria-labelledby="modal-titulo"><div class="modal-cab"><button type="button" class="modal-x" aria-label="Cerrar">×</button></div><div class="modal-cuerpo"><h2 id="modal-titulo"></h2><div id="modal-texto" class="texto"></div></div></dialog>
<div id="barra"''')
rep('\n})();\n</script>', '''
/* «Leer más»: el texto se abre en una ventana a pantalla completa con una X grande arriba a la derecha. */
var modal=document.getElementById('modal'),mTit=document.getElementById('modal-titulo'),mTxt=document.getElementById('modal-texto'),origen=null;
document.addEventListener('click',function(e){var b=e.target.closest('[data-modal]');if(!b)return;
var f=document.getElementById(b.dataset.modal);if(!f)return;origen=b;
mTit.textContent=f.dataset.titulo||b.textContent;mTxt.innerHTML=f.innerHTML;modal.querySelector('.modal-cuerpo').scrollTop=0;
document.body.classList.add('overflow-hidden');modal.showModal()});
modal.querySelector('.modal-x').addEventListener('click',function(){modal.close()});
modal.addEventListener('close',function(){document.body.classList.remove('overflow-hidden');if(origen)origen.focus()});

/* Reseñas: puntos que siguen al deslizar en móvil */
var carril=document.querySelector('.resenas'),puntos=[].slice.call(document.querySelectorAll('.puntos i'));
function marcar(){var w=carril.firstElementChild.getBoundingClientRect().width||1,i=Math.round(carril.scrollLeft/w);puntos.forEach(function(p,k){p.classList.toggle('activo',k===i)})}
carril.addEventListener('scroll',marcar,{passive:true});marcar();
})();
</script>''')
open(p, 'w', encoding='utf-8').write(s)
