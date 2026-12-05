"""Construye la v2 de index.html a partir de la v1, aplicando la auditoría móvil.
Reaprovecha el texto de Kora tal cual; solo reordena, recorta repeticiones y cambia la estructura."""
import re, sys

src, dst = sys.argv[1], sys.argv[2]
L = open(src, encoding='utf-8').read().split('\n')
ln = lambda n: L[n - 1]

def cut(s, start, end=None):
    i = s.index(start)
    if end is None:
        return s[i:]
    return s[i:s.index(end, i)]

CTA = '<div class="cta-bloque"><a href="#contacto" class="boton boton-accion">Hablemos de tu oposición</a></div>'

# ---------- cabeza ----------
head = '\n'.join(L[0:21])
head = head.replace('Comunidad Valenciana', 'Comunitat Valenciana')

menu_boton = ln(26)
nav_clases = re.search(r'<nav id="menu" aria-label="Principal" class="([^"]+)"', ln(27)).group(1)
enl = 'class="no-underline lg:inline-flex lg:min-h-11 lg:items-center lg:hover:underline"'
nav = (f'<nav id="menu" aria-label="Principal" class="{nav_clases}">'
       f'<a href="#grupo" {enl}>Próximo grupo y precio</a>'
       f'<a href="#nosotras" {enl}>Nosotras</a>'
       f'<a href="#preparacion" {enl}>Preparación</a>'
       f'<a href="#preguntas" {enl}>Preguntas</a>'
       '<a href="#contacto" class="boton boton-accion menu-cta">Hablemos de tu oposición</a></nav>')
cabecera = (ln(22) + '\n'
            '<header id="cabecera" class="cabecera sticky top-0 z-50 border-b border-(--linea) bg-marfil">\n'
            + ln(24) + '\n' + ln(25) + '\n' + menu_boton + '\n' + nav + '\n</div></header>')

# ---------- 1. portada ----------
portada = '''<section class="contenedor pt-7 pb-12 lg:pt-20 lg:pb-24"><div class="portada">
<div class="p-titulo"><p class="etiqueta">Oposiciones de Educación Infantil · Comunitat Valenciana</p>
<h1>La plaza es la meta. <span class="block text-oliva">La pedagogía, el camino.</span></h1></div>
<div class="datos"><p class="datos-titulo"><img src="isotipo.svg" alt="" width="40" height="40">Próximo grupo</p><dl><div><dt>Empieza</dt><dd>Enero de 2027</dd></div><div><dt>Horario</dt><dd>Martes, 17.30 a 20.30</dd></div><div><dt>Lugar</dt><dd>Petrer, presencial</dd></div><div><dt>Cuota</dt><dd>200 € al mes</dd></div></dl></div>
<div class="p-texto"><p class="entrada">Preparación en grupo reducido con dos maestras de la escuela pública.</p>
<div class="acciones"><a id="cta-portada" href="#contacto" class="boton boton-accion">Hablemos de tu oposición</a><a href="#grupo" class="enlace">Ver fechas y precio</a></div></div>
</div></section>'''

# ---------- 2. para quién: perfiles visibles ----------
pq = ln(47)
perfiles = re.findall(r'<h3 class="!text-\[19px\]">(.*?)</h3>.*?<p class="px-6 pb-6">(.*?)</p>', pq)
assert len(perfiles) == 5, perfiles
para_quien = ('<section id="para-quien" class="arena bloque"><div class="contenedor"><div class="centro mb-8 lg:mb-12"><p class="etiqueta">Para quién</p><h2>¿Es Kora para ti?</h2></div>'
              '<ul class="perfiles">' + ''.join(f'<li><h3>{t}</h3><p>{p}</p></li>' for t, p in perfiles) + '</ul>'
              + CTA + '</div></section>')

# ---------- 3. voces: sin el hueco ----------
voces = ln(48)
hueco = '<p class="menor mt-6">Porcentaje de aprobados y plazas: [datos pendientes de Kora]</p>'
assert hueco in voces
voces = voces.replace(hueco, '<!-- Pendiente de Kora: porcentaje de aprobadas y plazas, con fuente y periodo. No publicar hasta tenerlo. -->' + CTA)
voces = voces.replace('<section class="bloque">', '<section id="voces" class="bloque">', 1)

# ---------- 4. próximo grupo ----------
mapa = 'https://www.google.com/maps/search/?api=1&amp;query=Genion+Lab+Petrer'
def dato(t, v): return f'<div><dt class="menor text-oliva-oscuro">{t}</dt><dd class="font-titulo text-[18px] leading-snug font-semibold">{v}</dd></div>'
grupo = ('<section id="grupo" class="salvia bloque"><div class="contenedor"><div class="centro mb-8 lg:mb-12"><p class="etiqueta">Próximo grupo</p><h2>Empezamos en enero de 2027.</h2></div>'
         '<div class="panel"><dl class="grid grid-cols-2 gap-x-5 gap-y-5 lg:grid-cols-3 lg:gap-x-8 lg:gap-y-7">'
         + dato('Inicio', 'Enero de 2027')
         + dato('Cuota', '<span class="whitespace-nowrap">200 € al mes</span>')
         + dato('Horario', 'Martes, de 17.30 a 20.30<span class="nota">Ajustable 15 minutos (17.45 a 20.45) si el grupo lo necesita.</span>')
         + dato('Lugar', f'<a href="{mapa}" class="enlace-mapa">Genion Lab</a>, espacio de coworking en Petrer')
         + dato('Grupo', 'Presencial y reducido, con plazas limitadas')
         + dato('Dedicación', '12 horas presenciales al mes, durante más de un curso escolar')
         + '</dl><!-- Pendiente de Kora: número de plazas. Es el único dato de urgencia legítimo. --></div>'
         '<div class="cuota mt-4"><h3>La cuota incluye</h3><p>Formación pedagógica y curricular, <strong>temario propio</strong> y todas las pruebas: <strong>programación</strong>, <strong>situaciones de aprendizaje</strong>, <strong>supuestos prácticos</strong> y <strong>defensa oral</strong>. Con <strong>correcciones individualizadas</strong> y el trabajo de revisión que hacemos fuera de las sesiones.</p></div>'
         + CTA + '</div></section>')

# ---------- 5. nosotras ----------
nos = ln(42)
paneles = re.findall(r'<div class="panel" id="n\d" role="region" aria-labelledby="n\db"><h3>(.*?)</h3><div class="texto">(.*?)</div></div>', nos)
assert len(paneles) == 8, len(paneles)
hitos = [('9,7 y 10', 'Nuestras notas como opositoras.'),
         ('+12 años', 'Formando a docentes en centros, CEFIRE, jornadas y congresos.'),
         ('6 años', 'Acompañando a opositoras, en el caso de una de nosotras.'),
         ('2008', 'El año en que preparamos juntas nuestras oposiciones.')]
trayectoria = ''.join(f'<h3>{h}</h3>{t}' for h, t in paneles)
nosotras = ('<section id="nosotras" class="arena bloque"><div class="contenedor"><div class="centro mb-8 lg:mb-12"><p class="etiqueta">Nosotras</p><h2>Dos maestras de la escuela pública desde 2009.</h2>'
            '<p>Somos dos amigas, maestras, ponentes y formadoras de docentes. Kora nace de una trayectoria compartida que comenzó mucho antes de este proyecto.</p></div>'
            '<!-- Pendiente de Kora: nombres y foto de las dos maestras (cambia la regla de «sin fotos» de AGENTS.md). -->'
            '<ul class="hitos">' + ''.join(f'<li><strong>{c}</strong><span>{t}</span></li>' for c, t in hitos) + '</ul>'
            f'<details class="mas mt-6"><summary>Toda nuestra trayectoria</summary><div class="texto trayectoria">{trayectoria}</div></details>'
            '</div></section>')

# ---------- 6. preparación ----------
prep = ln(43)
pest_prep = cut(prep, '<div class="pest" data-pestanas style="--n:7">')
preparacion = ('<section id="preparacion" class="bloque"><div class="contenedor"><div class="centro mb-8 lg:mb-12"><p class="etiqueta">Nuestra manera de preparar</p>'
               '<h2>Formación pedagógica y todas las pruebas de la oposición.</h2>'
               '<p>Partimos de la vida del aula, de sus posibilidades, sus preguntas, sus contradicciones y su complejidad. El temario, la programación, las situaciones de aprendizaje, los supuestos prácticos y la defensa oral no son piezas independientes, sino expresiones de una misma identidad docente.</p></div>'
               + pest_prep)

# ---------- 7. nuestra mirada: manifiesto + tribu + cita de la portada ----------
man = ln(41)
pest_man = cut(man, '<div class="pest" data-pestanas style="--n:5">')
assert pest_man.endswith('</div></div></section>')
pest_man = pest_man[:-len('</div></div></section>')]  # cierra pest
pest_man = pest_man.replace('style="--n:5"', 'style="--n:6"')
tribu_txt = ln(46)
tribu_p = re.search(r'<div class="texto"><p>(.*?)</p>', tribu_txt).group(1)
tribu_cita = re.search(r'<p class="cita border-l-2 border-terracota pl-5">(.*?)</p>', tribu_txt).group(1)
tribu_mas = re.search(r'<details class="mas"><summary>Así aprendemos juntas</summary><div class="texto">(.*?)</div></details>', tribu_txt).group(1)
tab_tribu = ('<button type="button" id="m5b" aria-controls="m5" aria-expanded="true"><span class="n" aria-hidden="true">06</span><span>Aprender en tribu</span><span class="signo" aria-hidden="true"></span></button>'
             '<div class="panel" id="m5" role="region" aria-labelledby="m5b"><h3>Tu oposición es personal. El camino es compartido.</h3><div class="texto">'
             f'<p>{tribu_p}</p><p class="cita-panel">{tribu_cita}</p>'
             f'<details class="mas"><summary>Así aprendemos juntas</summary><div class="texto">{tribu_mas}</div></details></div></div>')
cita_portada = re.search(r'<p class="cita">(.*?)</p>', ln(38)).group(1)
por_que = re.search(r'<details class="mas"><summary>Por qué preparamos así</summary>.*?</details>', ln(39)).group(0).replace(' text-left', '')
mirada = ('<section id="mirada" class="sobre-oliva bloque"><div class="contenedor"><div class="centro mb-8 lg:mb-12"><p class="etiqueta">Nuestra mirada</p><h2>Preparar una oposición. Construir una mirada.</h2>'
          f'<p class="cita mt-6">{cita_portada}</p>{por_que}</div>'
          + pest_man + tab_tribu + '</div></div></section>')

# ---------- 8. preguntas: primero las prácticas, sin repeticiones ----------
faq = ln(50)
items = re.findall(r'<details class="border-t border-\(--linea\)"><summary[^>]*>(.*?)<span aria-hidden="true" class="signo"></span></summary><div class="texto pb-7">(.*?)</div></details>', faq)
F = {q: a for q, a in items}
assert len(F) == 10, len(F)
def q(t): return t
nuevas = [
 ('¿La preparación es presencial u online?', F['¿La preparación es presencial u online?']),
 ('¿Cuántas horas presenciales incluye la preparación?', F['¿Cuántas horas presenciales incluye la preparación?']),
 ('¿Puedo preparar con vosotras si nunca he opositado?', F['¿Puedo preparar con vosotras si nunca he opositado?']),
 ('¿La preparación es individual o grupal?', F['¿La preparación es individual o grupal?']),
 ('¿Necesito tener una programación elaborada?', '<p>No. Tanto si partes de una programación previa como si comienzas desde cero, construiremos y revisaremos tu propuesta paso a paso.</p><p>Te acompañaremos tanto en la elaboración de tu propuesta como en las dificultades e inseguridades que puedan surgir durante el proceso.</p>'),
 ('¿Todas tendremos la misma programación?', F['¿Todas tendremos la misma programación?']),
 ('¿Tengo que compartir vuestro enfoque pedagógico?', '<p>Nuestra formación parte de los fundamentos y la práctica de una escuela viva y activa, pero no necesitas tener experiencia previa en este enfoque.</p><p>Esta mirada es transversal a todas las pruebas de la oposición. El objetivo es que amplíes tu conocimiento pedagógico y construyas tu propio criterio docente.</p>'),
 ('¿Trabajáis todas las pruebas? ¿Dais temario?', '<p>Sí. Abordamos la preparación de manera integral: temario, supuestos prácticos, programación, situaciones de aprendizaje y defensa oral, con un temario de elaboración propia.</p><p><a href="#preparacion">Ver cómo trabajamos cada prueba</a></p>'),
]
for _, a in nuevas:
    assert a
sum_cls = re.search(r'<summary class="([^"]+)">', faq).group(1)
faq_html = ''.join(f'<details class="border-t border-(--linea)"><summary class="{sum_cls}">{p}<span aria-hidden="true" class="signo"></span></summary><div class="texto pb-7">{a}</div></details>' for p, a in nuevas)
preguntas = ('<section id="preguntas" class="bloque"><div class="contenedor"><div class="centro mb-8 lg:mb-12"><p class="etiqueta">Preguntas frecuentes</p><h2>Antes de decidirte.</h2></div>'
             '<!-- Pendiente de Kora: respuestas reales a las dudas de compra, para ponerlas primero: cuántas plazas hay, si hay matrícula o permanencia, coste total, qué pasa si te incorporas más tarde, lengua de trabajo, para qué convocatoria se prepara, cómo se reserva la plaza y qué pasa después de escribir. -->'
             f'<div class="max-w-[860px] border-b border-(--linea)">{faq_html}</div>' + CTA + '</div></section>')

# ---------- 9. contacto: formulario primero ----------
c_nombre, c_email, c_tel = ln(53), ln(54), ln(55)
c_online = ln(57)
c_priv = ln(58).replace('He leído y acepto la política de privacidad.', 'He leído y acepto la política de privacidad.<!-- Pendiente: enlazar a la política de privacidad cuando exista. -->')
contacto = ('<section id="contacto" class="arena bloque"><div class="contenedor contacto">\n'
            '<div class="c-intro"><p class="etiqueta">Contacto</p><h2>Te contamos todo sobre el próximo grupo.</h2><p class="mt-3">Déjanos tus datos y te escribimos con la información y las condiciones de inscripción.</p></div>\n'
            '<div class="panel c-form"><form id="formulario" novalidate class="flex flex-col gap-5">\n'
            + c_nombre + '\n' + c_email + '\n' + c_tel + '\n'
            '<fieldset class="opciones"><legend>¿En qué punto estás? <span class="font-normal">(opcional)</span></legend>'
            '<label><input type="radio" name="Situación" value="Es mi primera oposición">Es mi primera oposición</label>'
            '<label><input type="radio" name="Situación" value="Ya he opositado">Ya he opositado</label>'
            '<label><input type="radio" name="Situación" value="Ya trabajo como maestra">Ya trabajo como maestra</label></fieldset>\n'
            '<div class="campo"><label for="c-msg">¿Algo más que quieras contarnos? (opcional)</label><input id="c-msg" name="Mensaje" type="text" autocomplete="off"></div>\n'
            + c_online + '\n' + c_priv + '\n'
            '<div><button type="submit" class="boton boton-accion">Enviar mensaje</button><p class="menor mt-3 text-oliva-oscuro">Usaremos tus datos solo para responder a tu consulta.</p></div>\n'
            + ln(60) + '\n' + ln(61) + '\n'
            '</form><div id="gracias" role="status" tabindex="-1" class="gracias" hidden><p class="font-titulo text-[22px] font-semibold leading-snug">Gracias. Hemos recibido tu mensaje.</p><p>Nos pondremos en contacto contigo para darte más información y resolver tus dudas. Mientras, puedes seguirnos en Instagram: <a href="https://www.instagram.com/kora.oposiciones/">@kora.oposiciones</a>.</p><!-- Pendiente de Kora: plazo real de respuesta y si contestáis por WhatsApp. --></div></div>\n'
            '<div class="directo c-directo"><p>¿Prefieres escribirnos directamente?</p><ul><li><span>Instagram</span><a href="https://www.instagram.com/kora.oposiciones/">@kora.oposiciones</a></li><li><span>Correo</span><a href="mailto:koraoposiciones@gmail.com">koraoposiciones@gmail.com</a></li></ul></div>\n'
            '</div></section>')

# ---------- 10. cierre y pie ----------
cierre = ('<section class="bloque text-center"><div class="contenedor"><h2 class="mx-auto max-w-[620px]">La plaza es la meta. <span class="block text-oliva">La pedagogía, el camino.</span></h2>'
          '<p class="cierre-enlaces">Escríbenos por <a href="https://www.instagram.com/kora.oposiciones/">Instagram</a> o a <a href="mailto:koraoposiciones@gmail.com">koraoposiciones@gmail.com</a></p>'
          '<img src="logo.svg" alt="Kora" width="576" height="214" class="mx-auto mt-12 h-14 w-auto"></div></section>')
pie = '\n'.join(L[64:68]).replace('Comunidad Valenciana', 'Comunitat Valenciana')
pie = pie.replace('<p>Aviso legal · Privacidad · Cookies</p>', '<p>Aviso legal · Privacidad · Cookies<!-- Pendiente: enlazar a las páginas legales cuando existan. --></p>')

barra = ('<div id="barra" class="barra" aria-hidden="true"><p><strong>Enero 2027</strong><span>200 € al mes · Petrer</span></p>'
         '<a href="#contacto" class="boton boton-accion" tabindex="-1">Hablemos de tu oposición</a></div>')

# ---------- script ----------
js = '\n'.join(L[68:120])
old_dir = "var directo=document.querySelector('.directo');if(CLAVE_FORMULARIO&&directo)directo.remove();"
assert old_dir in js
js = js.replace(old_dir, '')
js = js.replace("   Con la clave puesta: envía de verdad y desaparecen el correo e Instagram del apartado «Contacto».\n   Sin clave: no envía nada y se muestran los dos como alternativa. */",
                "   Con la clave puesta: envía de verdad. Sin clave: no envía nada y avisa. Correo e Instagram se muestran siempre. */")
old_ok = ".then(function(r){return r.json()}).then(function(r){if(!r.success)throw 0;form.reset();aviso.textContent='Gracias por tu interés en Kora. Hemos recibido tu solicitud y nos pondremos en contacto contigo para facilitarte más información y resolver tus dudas.'})"
assert old_ok in js
js = js.replace(old_ok, ".then(function(r){return r.json()}).then(function(r){if(!r.success)throw 0;form.reset();aviso.textContent='';form.hidden=true;var g=document.getElementById('gracias');g.hidden=false;g.focus()})")
old_scroll = "if(!ancho.matches&&!vida&&x.getBoundingClientRect().top<64)x.scrollIntoView()"
assert old_scroll in js
js = js.replace(old_scroll, "if(!ancho.matches&&!vida&&x.getBoundingClientRect().top<72)x.scrollIntoView({block:'start'})")
extra = '''
/* Móvil: la cabecera se esconde al bajar y vuelve al subir; la barra de contacto aparece
   cuando el botón de la portada sale de la vista y se esconde cuando se ve el contacto. */
var cab=document.getElementById('cabecera'),barra=document.getElementById('barra'),previo=window.scrollY;
window.addEventListener('scroll',function(){var y=window.scrollY;
if(!ancho.matches&&!abierto()){cab.classList.toggle('cabecera-oculta',y>previo&&y>200)}else cab.classList.remove('cabecera-oculta');
previo=y},{passive:true});
if('IntersectionObserver' in window){
var portadaFuera=false,contactoVisible=false;
function barraPoner(){var v=portadaFuera&&!contactoVisible;barra.classList.toggle('barra-ver',v);barra.setAttribute('aria-hidden',!v);barra.querySelector('a').tabIndex=v?0:-1}
new IntersectionObserver(function(e){portadaFuera=!e[0].isIntersecting&&e[0].boundingClientRect.top<0;barraPoner()}).observe(document.getElementById('cta-portada'));
new IntersectionObserver(function(e){contactoVisible=e.some(function(x){return x.isIntersecting});barraPoner()}).observe(document.getElementById('contacto'));
}
'''
js = js.replace('\n})();\n</script>', extra + '})();\n</script>')
assert 'barraPoner' in js

body = '\n'.join([
    cabecera,
    '<main id="contenido" tabindex="-1">',
    portada, para_quien, voces, grupo, nosotras, preparacion, mirada, preguntas, contacto, cierre,
    '</main>', pie, barra, js, '</body>', '</html>', ''])
out = head + '\n' + body
open(dst, 'w', encoding='utf-8').write(out)
print('bytes', len(out.encode()), 'antes', len('\n'.join(L).encode()))
