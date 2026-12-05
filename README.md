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

## Edición por Kora con Codex (ChatGPT)

Repositorio público en GitHub, sin colaboradores. La persona de Kora trabaja en su propio fork: conecta su fork a Codex, Codex lee `AGENTS.md` (reglas, diseño y tono para hablar con alguien no técnico), ella acepta los cambios en su fork y abre un pull request contra este repositorio (Contribute › Open pull request). Solo Aitor hace el merge a `main`, que despliega en producción. El proyecto de Vercel está conectado a este repositorio desde el 2026-11-30 (rama de producción `main`): cada merge a `main` se publica solo, y cada PR tiene vista previa. Los PR desde forks tienen la protección de forks de Vercel activa, así que su vista previa necesita que Aitor la autorice desde el aviso del PR. Guía para ella, en lenguaje llano: `GUIA.md`. Estos tres archivos de documentación no se despliegan (`.vercelignore`).

Este repositorio está fuera del monorepo de `~/code` (excluido en `~/code/.gitignore`, igual que billar-web).

## Pendiente antes de pasarla a real
- Contenido de Kora: manifiesto definitivo, nombres, trayectoria y foto de las maestras, testimonios reales, dirección, hora, fecha de inicio, plazas, precio y respuestas de las preguntas frecuentes.
- Conectar el formulario a algún destino (email, CRM o Formspree, por ejemplo) con su aviso de privacidad.
- Quitar el noindex (`<meta name="robots">` en `index.html` y `vercel.json`).
- Dominio propio y analítica, si procede.

Creado el 2026-11-30.
