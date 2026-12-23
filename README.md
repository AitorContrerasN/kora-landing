# Kora · landing (maqueta)

Estado: **maqueta publicada**. Versión vigente: **v4** (2026-12-05). El formulario no envía nada hasta que se pegue la clave de Web3Forms y no está indexada en buscadores (noindex por meta y por cabecera).

Documentación:
- [docs/decisiones.md](docs/decisiones.md): qué se ha decidido, por qué, mapa de versiones y lo pendiente. **Empieza por aquí si llegas nuevo.**
- [docs/auditoria-movil.md](docs/auditoria-movil.md): auditoría de contenidos y navegación móvil.
- [AGENTS.md](AGENTS.md): reglas para editar la web (Codex y cualquier asistente).
- [GUIA.md](GUIA.md): guía de Yolanda para cambiar la web con su asistente (Codex o Claude).

Antes de dar un cambio por bueno: `npm install`, `npm run pantallas:instalar` (la primera vez) y `npm run pantallas`, que pasa la prueba de pantalla y la de contenido.

## Qué es
Una landing de una sola página para Kora Oposiciones (preparación de oposiciones de Educación Infantil, Comunitat Valenciana, presencial en Petrer). Es un HTML estático con Tailwind CSS v4, sin backend. Vercel no compila nada: `styles.css` se genera antes de subir los cambios con `npx @tailwindcss/cli@4 -i tailwind.input.css -o styles.css --minify` (necesita `tailwindcss@4` instalado).

## De dónde salen y a dónde van los datos
- El diseño nace en el lienzo de Claude «Kora creatividad versiones», pestaña Web (https://claude.ai/artifact/JX3kbMyHtAuCZ1PeBoxEzg#page-web), archivo `project/Landing.dc.html`.
- `index.html` se generó desde ese archivo con un script que despliega los bucles (método, grupo, preguntas, testimonios) en HTML fijo. Desde ahora la fuente de verdad es `index.html`: si cambias el lienzo, no se actualiza solo.
- Formulario: envía a Web3Forms (`api.web3forms.com`) solo cuando se pega la clave en `CLAVE_FORMULARIO` (script de `index.html`). Hoy la clave está vacía: no envía nada y avisa a la visitante de que escriba por correo o Instagram.
- Medición: banner de cookies propio, GTM y GA4. Todo está explicado en [docs/medicion.md](docs/medicion.md).

## Dónde corre
Vercel, cuenta personal (scope `aitor17`), proyecto `kora-landing`. Sitio estático servido por la CDN de Vercel.

URL de producción: https://kora-landing-two.vercel.app (primer despliegue: 2026-11-30, estado Ready).

Dominio definitivo: `koraoposiciones.com`, comprado en Cloudflare Registrar el 2026-11-30. Cloudflare solo hace de DNS; la web la sirve Vercel. Registros en Cloudflare, los dos con la nube gris (DNS only):

| Tipo | Nombre | Valor |
|---|---|---|
| A | `@` | `76.76.21.21` |
| CNAME | `www` | `cname.vercel-dns.com` |

Son los valores genéricos de Vercel, que siguen siendo válidos. Vercel propone como primera opción `23a0a47c39aa8feb.vercel-dns-016.com` para los dos; no hace falta cambiarlos mientras funcionen.

`www.koraoposiciones.com` redirige con 301 a `koraoposiciones.com` (regla en `vercel.json`). Comprobar: `vercel domains inspect koraoposiciones.com --scope aitor17`.

## De qué depende
- Google Fonts (Fraunces y DM Sans), cargadas desde fonts.googleapis.com.
- `logo.svg`, `isotipo.svg`, `isotipo-lista.svg` y `textura-lino.png`. `logo.jpg` queda del primer diseño y ya no se usa.

## Flujo
```
Lienzo Claude (Landing.dc.html)
        │  script de conversión (una vez)
        ▼
index.html + styles.css + svg  ──git push a main── --prod──▶  Vercel (aitor17/kora-landing)  ──▶  URL pública *.vercel.app
```
En texto: el diseño del lienzo se convirtió una vez en `index.html`; ese archivo y el logo se suben con la CLI de Vercel, que los publica en una URL pública.

## Cómo se ve cuando funciona y cuando falla
- Funciona: la URL carga la página completa con tipografías Fraunces (titulares) y DM Sans (texto).
- Fallo típico: tipografías del sistema (Georgia o sans genérica) significa que Google Fonts no ha cargado; logo roto significa que falta `logo.svg` en el despliegue.

## Por dónde empezar si falla
1. `cd ~/code/kora-landing && vercel ls` para ver los despliegues y su estado.
2. Redesplegar: hacer push a `main` (se publica solo) o, a mano, `vercel --prod --scope aitor17`.
3. Comprobar que `index.html`, `styles.css` y los `.svg` están en la carpeta.
4. Si el check de Vercel de un PR sale en rojo con «Authorization required to deploy» o un aviso de que el autor no tiene acceso, abrir **Details** en el PR con la sesión de Vercel de Aitor y autorizar. Si pasa en todos los PR de Yolanda, valorar añadirla al equipo de Vercel (puede requerir plan de pago).

## Versión 4: el texto de Kora, entero y protegido

Estado: **versión vigente** (rama `v4`, 2026-12-05; se publica al fusionar su PR en `main`). Estructura de la v3 con el texto de la web publicada recuperado palabra por palabra.

Por qué: la v2 y la v3 habían quitado o resumido texto de Kora para acortar la página. Comparación de la web publicada (https://koraoposiciones.com, idéntica al commit `33853b1`) con la v3: de 285 bloques de texto, 203 iguales, 45 eliminados (unas 540 palabras) y 37 recortados (unas 350); y 17 bloques escritos por Claude (unas 120 palabras).

Qué hace la v4:
- Recupera los títulos y etiquetas originales de cada apartado.
- Devuelve todo lo eliminado; lo largo va en ventanas a pantalla completa: «Cómo organizamos la formación», «Ajuste de horario», «Más allá de las sesiones presenciales», «La cuota incluye», la trayectoria completa con «Hace años / Hoy», las 10 preguntas frecuentes originales.
- Las dos frases que salieron de la portada están en la entrada de Nosotras.
- Donde había un texto de Kora, sustituye el de Claude (entrada y agradecimiento de Contacto, «También puedes escribirnos directamente:», datos de Próximo grupo, «Comunidad Valenciana»).

### Protección del texto (`npm run contenido`)

- `contenido/kora.json`: el texto de Kora congelado (299 bloques), con su fuente y fecha.
- `contenido/excluidos.json`: textos de Kora quitados a propósito, con motivo (2: el botón «Conoce nuestra preparación» y el hueco de datos pendientes).
- `contenido/interfaz.json`: textos que no son de Kora y están aprobados, con motivo (12: botones, opciones del formulario, línea de datos de la portada, barra fija).
- `tests/contenido.spec.js`: abre la página en WebKit (iPhone 13) y falla si falta o cambia un texto de Kora (comparación exacta salvo espacios) o si aparece un texto que no es de Kora y no está aprobado. Se ejecuta también con `npm run pantallas`.
- `tests/congelar-contenido.js` (`npm run contenido:congelar -- archivo.html "fuente"`): vuelve a congelar cuando Kora cambia su texto a propósito.

```
contenido/kora.json + interfaz.json + excluidos.json ──▶ tests/contenido.spec.js ◀── index.html servido en :4173
                                                              │
                                                              ▼
                                       «faltan» (texto de Kora perdido) / «nuevos» (texto sin aprobar)
```
En texto: la prueba compara el texto de la página con el de Kora y con la lista de aprobados, y enumera lo que falta y lo que sobra.

Cómo se ve cuando funciona: `passed`. Cuando falla: la lista exacta de textos que faltan o sobran. Por dónde empezar si falla: si el cambio era a propósito de Kora, volver a congelar; si no, restaurar el texto.

Último uso: 2026-12-05, todo correcto. Comprobada además con una prueba de mutación: detecta una palabra quitada en una respuesta y un texto inventado.

## Versión 3: portada reducida y menos ruido

Estado: **histórica** (rama `v3`). Lo que se mantiene y lo que se deshizo en la v4: `docs/decisiones.md`.
- Portada: lema, una línea «Oposiciones de Infantil en Petrer / Enero 2027 · martes · 200 € al mes» y el botón (propuesta 2 de las diez del artefacto, pestaña «Portadas»).
- Fuera las etiquetas pequeñas encima de los títulos; cada título se explica solo.
- Voces: tarjetas con una frase literal de cada reseña, carril deslizable en móvil y la reseña completa en ventana.
- Todos los «Leer más» se abren en una ventana a pantalla completa con X grande (`#modal`), no en desplegable.
- Tipografía: un solo color secundario (`--tenue`) y títulos de tarjeta en carbón.
- Próximo grupo: 6 datos cortos. Alto de la página en iPhone 13: 13,6 pantallas.

## Versión 2: estructura tras la auditoría móvil

Estado: **histórica** (rama `v2-auditoria`). Aplica la auditoría de estructura y navegación móvil (informe: `docs/auditoria-movil.md`). La v4 recupera el texto de Kora que aquí se recortó.

Qué cambia frente a la v1, medido en iPhone 13 con Safari:
- Fecha, horario, lugar y cuota pasan de la pantalla 12 a la primera, en la caja «Próximo grupo» de la portada.
- Nuevo orden: portada, Para quién, Voces, Próximo grupo, Nosotras, Preparación, Nuestra mirada, Preguntas, Contacto y cierre.
- Botón «Hablemos de tu oposición» cada dos o tres pantallas y barra fija de contacto en móvil (`#barra`): aparece cuando el botón de la portada sale de la vista y se esconde al llegar a Contacto. La cabecera se esconde al bajar y vuelve al subir.
- Contacto: formulario justo bajo el titular, «¿En qué punto estás?» con tres opciones de un toque, correo e Instagram siempre visibles y mensaje de agradecimiento que sustituye al formulario tras enviar.
- Menos repetición: Tribu entra como pestaña de Nuestra mirada, fuera el bloque «Hace años / Hoy», horario en una sola fila, preguntas frecuentes de 10 a 8 sin repetir el método.
- Sin el hueco «[datos pendientes de Kora]».
- Alto de la página: de 17,6 a 15,4 pantallas.

Pendiente de datos de Kora (están como comentarios `Pendiente` en `index.html`): clave de Web3Forms, política de privacidad y páginas legales con sus enlaces, nombres y foto de las maestras, número de plazas, respuestas a las dudas de compra (plazas, matrícula, coste total, lengua, convocatoria, cómo se reserva), plazo de respuesta y si atienden por WhatsApp, porcentaje de aprobadas.

Cómo se generó: el script `docs/historial/build_v2.py` reordenó y recortó el `index.html` de la v1 reutilizando los textos de Kora tal cual; a partir de aquí la fuente de verdad vuelve a ser `index.html`.

## Pantalla de referencia y pruebas de pantalla

Estado: **real** desde el 2026-12-05. Solo corre en local; Vercel no lo ve (está en `.vercelignore`).

Qué es: un estándar de pantalla para decidir el tamaño y la colocación de los componentes, más una prueba automática que lo comprueba.

Criterio: **escenario peor**. Probamos en la pantalla más pequeña de las habituales, que además es de las más usadas. Si la web funciona en la pequeña, funciona en las grandes; al revés no está garantizado. Por eso se decide primero en móvil y no en escritorio. Matiz: hay iPhone aún más estrechos (iPhone SE y 13 mini, 375 px de ancho), con menos uso; si algún día se quieren cubrir, se añaden como otra pantalla en `playwright.config.js`.

| Referencia | Dispositivo y navegador | Viewport útil (CSS px) | Por qué |
|---|---|---|---|
| Móvil, principal | iPhone 13 con Safari (motor WebKit) | 390 x 664 | Uno de los iPhone más usados. 664 px es el alto con las barras de Safari visibles, que es lo mínimo que ve la visitante al llegar: escenario conservador. Pantalla física 390 x 844 a 3x. |
| Escritorio, secundaria | Safari de escritorio | 1440 x 900 | Comprobación de que el diseño ancho no se rompe. |

Medidas tomadas del perfil `iPhone 13` de Playwright 1.65 (`devices['iPhone 13']`). Cuando la visitante hace scroll, Safari encoge sus barras y la vista crece; por eso se diseña para 664 px y no para el alto de pantalla completo. Regla práctica: lo que tenga que verse sin scroll (propuesta de valor y botón de contacto) cabe en 390 x 664.

De dónde salen y a dónde van los datos: la prueba levanta la web en `http://127.0.0.1:4173` con el servidor de Python, la abre con WebKit simulando cada pantalla y escribe el resultado en `capturas/<pantalla>/` (no se sube a git):
- `primera-pantalla.png`: lo que se ve sin hacer scroll.
- `pagina-completa.png`: la página entera.
- `medidas.txt`: alto total y número de pantallas de scroll.
- `zonas-tactiles-pequenas.txt`: botones y enlaces de menos de 44 px (mínimo de Apple). Es un aviso, no hace fallar la prueba.

La prueba falla si algo se sale del ancho de la pantalla (scroll horizontal) o si un campo del formulario tiene letra de menos de 16 px (Safari en iPhone hace zoom al tocarlo).

```
index.html ──servidor local :4173──▶ Playwright + WebKit (iPhone 13 / Safari escritorio) ──▶ capturas/ + resultado en terminal
```
En texto: la web local se abre con el motor de Safari en dos tamaños; el resultado sale por la terminal y las capturas quedan en `capturas/`.

De qué depende: Node y npm, `@playwright/test` (dependencia de desarrollo, en `package.json`), el motor WebKit de Playwright (en `~/Library/Caches/ms-playwright/`) y `python3`. No afecta a la web publicada: `package.json` y las pruebas no se despliegan.

Cómo usarlo:
1. Primera vez en un equipo: `npm install` y `npm run pantallas:instalar`.
2. `npm run pantallas` (las dos pantallas) o `npm run pantallas:movil` (solo iPhone 13).
3. Para ver la web a mano: `npm run servir` y abrir http://127.0.0.1:4173. En Chrome, DevTools › modo dispositivo › iPhone 13 da el mismo ancho, pero no el alto con barras de Safari: pon 390 x 664 a mano.

Cómo se ve cuando funciona: `2 passed` en la terminal. Cuando falla: `failed` con la lista de elementos que se salen del ancho o de los campos con letra pequeña.

Por dónde empezar si falla: si dice que no encuentra WebKit, `npm run pantallas:instalar`. Si el puerto 4173 está ocupado, cierra el otro servidor o cambia el puerto en `playwright.config.js`. Si falla por desborde, el mensaje dice qué elemento y en qué píxeles.

Último uso: 2026-12-05, 2 pruebas correctas. Móvil: 11.697 px de alto, 17,6 pantallas de scroll; 4 zonas táctiles pequeñas (enlaces de correo e Instagram de 30 px de alto y las dos casillas del formulario de 22 px).

## Edición por Kora con Codex (ChatGPT)

Repositorio público en GitHub. Desde el 2026-12-05 Yolanda (`YAGYols`), de Kora, es colaboradora con permiso de escritura y el mismo peso que Aitor (invitación aceptada el 2026-12-05): trabaja en ramas de este repositorio, no en un fork, y puede aceptar PR y hacer merge a `main` igual que él. Conecta este repositorio a Codex, Codex lee `AGENTS.md` (reglas, diseño y tono para hablar con alguien no técnico) y abre un PR contra `main` (Create PR). El proyecto de Vercel está conectado a este repositorio desde el 2026-11-30 (rama de producción `main`): cada merge a `main` se publica solo, y cada PR tiene vista previa. Como las ramas están en este repositorio, la vista previa sale sin autorización (la protección de forks de Vercel solo afecta a PR desde forks, como el PR #1, el último que hizo desde su fork). Lo que sigue siendo solo de Aitor son las cuentas: Vercel (scope `aitor17`, plan personal) y Cloudflare (dominio y DNS); Yolanda no tiene acceso a ellas. Sin comprobar: si Vercel llegara a bloquear despliegues porque el autor del commit no es miembro del equipo de Vercel, el aviso saldría en el PR; en ese caso, ver la sección «Por dónde empezar si falla». Guía para ella, en lenguaje llano: `GUIA.md`. Estos tres archivos de documentación no se despliegan (`.vercelignore`).

Este repositorio está fuera del monorepo de `~/code` (excluido en `~/code/.gitignore`, igual que billar-web).

## Pendiente antes de pasarla a real
- Lista completa y actualizada en `docs/decisiones.md`, sección «Lo que no se ha tratado o queda pendiente».
- Pegar la clave de Web3Forms y publicar la política de privacidad y los textos legales con sus enlaces.
- Datos de Kora: nombres y foto de las maestras, plazas, respuestas a las dudas de compra, plazo de respuesta, porcentaje de aprobadas.
- Quitar el noindex (`<meta name="robots">` en `index.html` y `vercel.json`).
- Textos legales (aviso legal, privacidad y cookies): pendientes de los datos del titular.

Creado el 2026-11-30.
