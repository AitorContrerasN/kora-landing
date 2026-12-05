# Kora · landing (maqueta)

Estado: **maqueta publicada**. La página está en Vercel, pero tiene huecos entre corchetes y el formulario no envía nada. No está indexada en buscadores (noindex por meta y por cabecera).

## Qué es
Una landing de una sola página para Kora Oposiciones (preparación de oposiciones de Educación Infantil, Comunitat Valenciana, presencial en Petrel). Es un HTML estático con Tailwind CSS v4, sin backend. Vercel no compila nada: `styles.css` se genera antes de subir los cambios con `npx @tailwindcss/cli@4 -i tailwind.input.css -o styles.css --minify` (necesita `tailwindcss@4` instalado).

## De dónde salen y a dónde van los datos
- El diseño nace en el lienzo de Claude «Kora creatividad versiones», pestaña Web (https://claude.ai/artifact/JX3kbMyHtAuCZ1PeBoxEzg#page-web), archivo `project/Landing.dc.html`.
- `index.html` se generó desde ese archivo con un script que despliega los bucles (método, grupo, preguntas, testimonios) en HTML fijo. Desde ahora la fuente de verdad es `index.html`: si cambias el lienzo, no se actualiza solo.
- No sale ningún dato: el botón del formulario es `type="button"` y no envía nada. No hay analítica ni cookies.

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
- Google Fonts (Fraunces y Open Sans), cargadas desde fonts.googleapis.com.
- `logo.jpg`: recorte del JPEG de la creatividad original. Sustituir por el logo vectorial cuando lo haya.

## Flujo
```
Lienzo Claude (Landing.dc.html)
        │  script de conversión (una vez)
        ▼
index.html + logo.jpg  ──vercel --prod──▶  Vercel (aitor17/kora-landing)  ──▶  URL pública *.vercel.app
```
En texto: el diseño del lienzo se convirtió una vez en `index.html`; ese archivo y el logo se suben con la CLI de Vercel, que los publica en una URL pública.

## Cómo se ve cuando funciona y cuando falla
- Funciona: la URL carga la página completa con tipografías Fraunces (titulares) y Open Sans (texto).
- Fallo típico: tipografías del sistema (Georgia o sans genérica) significa que Google Fonts no ha cargado; logo roto significa que falta `logo.jpg` en el despliegue.

## Por dónde empezar si falla
1. `cd ~/code/kora-landing && vercel ls` para ver los despliegues y su estado.
2. Redesplegar: hacer push a `main` (se publica solo) o, a mano, `vercel --prod --scope aitor17`.
3. Comprobar que `index.html` y `logo.jpg` están en la carpeta.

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

Repositorio público en GitHub, sin colaboradores. La persona de Kora trabaja en su propio fork: conecta su fork a Codex, Codex lee `AGENTS.md` (reglas, diseño y tono para hablar con alguien no técnico), ella acepta los cambios en su fork y abre un pull request contra este repositorio (Contribute › Open pull request). Solo Aitor hace el merge a `main`, que despliega en producción. El proyecto de Vercel está conectado a este repositorio desde el 2026-11-30 (rama de producción `main`): cada merge a `main` se publica solo, y cada PR tiene vista previa. Los PR desde forks tienen la protección de forks de Vercel activa, así que su vista previa necesita que Aitor la autorice desde el aviso del PR. Guía para ella, en lenguaje llano: `GUIA.md`. Estos tres archivos de documentación no se despliegan (`.vercelignore`).

Este repositorio está fuera del monorepo de `~/code` (excluido en `~/code/.gitignore`, igual que billar-web).

## Pendiente antes de pasarla a real
- Contenido de Kora: manifiesto definitivo, nombres, trayectoria y foto de las maestras, testimonios reales, dirección, hora, fecha de inicio, plazas, precio y respuestas de las preguntas frecuentes.
- Conectar el formulario a algún destino (email, CRM o Formspree, por ejemplo) con su aviso de privacidad.
- Quitar el noindex (`<meta name="robots">` en `index.html` y `vercel.json`).
- Dominio propio y analítica, si procede.

Creado el 2026-11-30.
