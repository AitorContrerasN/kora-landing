# Decisiones y registro de trabajo

Registro fechado de lo que se ha decidido sobre la web de Kora, por qué, y lo que queda abierto. Lo más reciente, arriba. Para entender cómo funciona hoy la web, empieza por el [README](../README.md); para las reglas de edición, [AGENTS.md](../AGENTS.md); para Yolanda, [GUIA.md](../GUIA.md).

## Mapa de versiones

| Versión | Rama | Commit | Qué es |
|---|---|---|---|
| v1 | `web-nueva-kora` | `33853b1` | Contenido de Kora y rediseño (PR #1 de Yolanda). Es la que estaba publicada el 2026-12-05. |
| Estándar de pantalla | `responsive-iphone13` | `6ff57eb` | iPhone 13 con Safari como referencia y prueba automática. |
| v2 | `v2-auditoria` | `e199fb5` | Estructura móvil tras la auditoría y flujo de colaboración con Yolanda. |
| v3 | `v3` | `24b7495` | Portada reducida, reseñas en tarjetas, textos largos en ventana. |
| v4 | `v4` | (este commit) | v3 con el texto de Kora recuperado entero y protegido por una prueba. **Es la buena.** |

Cada rama parte de la anterior, así que la historia completa está en `v4`.

```
main (25ac63e, PR #1) ─┐
33853b1 v1 ── 6ff57eb pantalla ── e199fb5 v2 ── 24b7495 v3 ── v4 ──▶ PR a main ──▶ Vercel publica
```
En texto: cada versión se construyó encima de la anterior; la v4 entra en `main` por un PR, y al fusionarlo Vercel publica.

## 2026-12-30 · Formulario propio, sin Web3Forms (Aitor)

- **Decisión:** el formulario lo envía una función propia en Vercel (`api/contacto.js`) con el Gmail de Kora. Sustituye a Web3Forms, que mandaba los datos a una empresa de India y guardaba copia tres años. Descartados Google Apps Script (otro panel que mantener) y Resend (otro proveedor con los datos).
- **Consecuencia:** quedan sin efecto los puntos sobre Web3Forms de la entrada siguiente. `package.json` pasa a desplegarse, porque la función necesita `nodemailer`.
- **Pendiente:** borrar en Web3Forms los envíos guardados y el formulario. Su clave sigue en el historial público del repositorio. Detalle en [formulario.md](formulario.md).

## 2026-12-30 · Medición del formulario y privacidad (Aitor)

- **Contexto:** el formulario volvió con el PR #10, conectado a Web3Forms, sin medición y sin aparecer en la política de privacidad.
- **Decisión:** el envío confirmado es un `contact` más, con `contact_method: formulario`. Así el evento clave de GA4 reúne todas las vías de contacto. El inicio y los errores son `engagement`.
- **Decisión:** GTM no cambia. La versión 5 publicada ya recoge `contact` y `engagement` con sus parámetros.
- **Decisión:** la política de privacidad describe el formulario y Web3Forms (Web3Creative, India). Fuente: su [documentación](https://docs.web3forms.com/getting-started/faq).
- **Pendiente:** acortar la conservación en Web3Forms y completar sus cláusulas contractuales tipo. Detalle en [medicion.md](medicion.md).

## 2026-12-23 · Medición y banner de cookies (Aitor)

- **Decisión:** banner propio con el funcionamiento de Cookiebot, sin contratarlo, porque Kora es una web personal y no se quiere gastar dinero.
- **Decisión:** GTM carga siempre, con el consentimiento denegado por defecto. Empezó en modo avanzado, como Heru; el mismo día Aitor lo cambia a **modo básico**: sin permiso no se envía nada a GA4.
- **Decisión:** pocos eventos con el detalle en parámetros: `page_view`, `contact` y `engagement`.
- **Estado:** publicado con el PR #8 en modo avanzado; el modo básico y las páginas legales van en el PR siguiente. Detalle en [medicion.md](medicion.md).
- **Decisión:** el titular de los textos legales es, de momento, Aitor, con domicilio en Genion Lab.
- **Pendiente:** titular definitivo, permiso de Genion Lab para usar su dirección y revisión profesional de los textos.

## 2026-12-05 · Yolanda, colaboradora activa

- La v4 está publicada en `main` (PR #2, commit `0def313`), con vista previa y producción de Vercel correctas.
- Yolanda ya es colaboradora (`write`). Puede trabajar con Codex o con Claude de escritorio: las reglas son las mismas (`AGENTS.md`) y el flujo, el de `GUIA.md` (rama en este repo, PR, vista previa, merge).
- Su sesión de Claude de escritorio se pone al día con un mensaje inicial que le pasa Aitor: le indica la versión vigente, su papel y qué leer primero.
- Sin comprobar: si su Claude de escritorio tiene GitHub conectado y puede crear ramas y PR. Si no puede, Yolanda avisa a Aitor.

## 2026-12-05 · Sesión de trabajo con Claude Code (Aitor)

### 1. PR #1 de Yolanda y el aviso de Vercel
- **Qué pasó:** el PR #1 (desde el fork `YAGYols/kora-landing`) mostraba el check de Vercel en rojo con «Authorization required to deploy».
- **Por qué:** protección de forks de Vercel. Un PR desde un fork de alguien fuera del equipo de Vercel necesita que el dueño autorice la vista previa. El código no tenía conflictos.
- **Decisión:** autorizar ese despliegue y, para que no se repita, que Yolanda trabaje en ramas del propio repositorio (ver punto 2). Se descartó desactivar la protección de forks porque el repositorio es público.

### 2. Yolanda pasa a colaboradora con el mismo peso que Aitor
- **Decisión de Aitor:** Yolanda (`YAGYols`) es colaboradora del repositorio, trabaja en ramas de este repo y puede aceptar PR y fusionar a `main`, igual que Aitor.
- **Hecho:** `GUIA.md` reescrita para ese flujo (aceptar invitación, Codex conectado a `AitorContrerasN/kora-landing`, Create PR, vista previa, Merge). `AGENTS.md` y el README actualizados.
- **Hecho (2026-12-05, tras publicar la v4):** Aitor la invitó y Yolanda aceptó; GitHub la muestra como colaboradora con permiso `write`. Su fork (`YAGYols/kora-landing`) queda desactualizado y no debe usarse: un PR desde él podría devolver la web a la v1.
- **Sin comprobar:** si el plan de Vercel de Aitor bloquea despliegues cuyo autor de commit no es del equipo de Vercel. Se verá en su primer PR desde una rama del repo.
- **Se queda solo en Aitor:** cuentas de Vercel (`aitor17`) y Cloudflare.

### 3. Pantalla de referencia: iPhone 13 con Safari, «escenario peor»
- **Decisión:** se diseña y se prueba primero en un iPhone 13 con Safari: 390 x 664 CSS px, el alto útil con las barras de Safari visibles.
- **Por qué:** es de los dispositivos más usados y de los más pequeños entre los habituales. Si funciona en el pequeño, funciona en los grandes; al revés no está garantizado.
- **Matiz:** iPhone SE y 13 mini son más estrechos (375 px) y se usan menos; no se cubren por ahora.
- **Hecho:** `playwright.config.js` y `tests/pantallas.spec.js` con el motor WebKit (Safari). Fallan si hay scroll horizontal o campos con letra de menos de 16 px; avisan de zonas táctiles de menos de 44 px; guardan capturas en `capturas/`.

### 4. Auditoría de contenidos y navegación móvil
- **Hecho:** auditoría de la v1 orientada a captar leads. 19 hallazgos, 6 de prioridad alta. Informe completo: [auditoria-movil.md](auditoria-movil.md).
- **Hallazgos de prioridad alta:** el formulario no envía (falta la clave de Web3Forms); fecha y precio aparecían en la pantalla 12 de 18; once pantallas sin botón de contacto; el botón no dejaba ver el formulario; un hueco «[datos pendientes de Kora]» a la vista; privacidad sin enlace.

### 5. v2: aplicar la auditoría
- **Decisión de Aitor:** aplicar todo lo que no dependiera de datos de Kora.
- **Se mantiene en la v4:** nuevo orden de secciones (portada, Para quién, Voces, Próximo grupo, Nosotras, Preparación, Nuestro manifiesto, Preguntas, Contacto, cierre); botón «Hablemos de tu oposición» cada dos o tres pantallas; barra fija de contacto en móvil; cabecera que se esconde al bajar; formulario primero en Contacto con opciones de un toque; correo e Instagram siempre visibles; Tribu como pestaña del manifiesto; sin el bloque «Hace años / Hoy» a la vista; sin el hueco de datos pendientes.
- **Se deshizo en la v4:** el recorte de textos de Kora y los títulos nuevos (ver punto 8).

### 6. v3: menos ruido
- **Peticiones de Aitor:** portada con menos información; no repetir etiqueta y título; un módulo de reseñas que no fuera solo texto; los «leer más» en ventana a pantalla completa con X grande; menos variantes de letra.
- **Se mantiene en la v4:** portada con lema, una línea de datos y el botón; reseñas en tarjetas con una frase literal y la reseña completa en ventana (carril deslizable en móvil); todos los «leer más» en ventana (`#modal`, botones `data-modal`); un solo color de texto secundario (`--tenue`).
- **Se deshizo en la v4:** quitar las etiquetas pequeñas y cambiar los títulos.

### 7. Portadas alternativas: descartadas
- Se prepararon dos rondas de propuestas de portada en el artefacto de la auditoría (pestaña «Portadas»): diez de enfoques distintos y ocho centradas en el USP.
- **Decisión de Aitor:** descartarlas todas y quedarse con la portada de la v3.

### 8. v4: el texto de Kora, entero y protegido
- **Problema:** la v2 y la v3 habían quitado o resumido texto de Kora para acortar. Comparación con la web publicada: de 285 bloques, 203 iguales, 45 eliminados (unas 540 palabras), 37 recortados (unas 350) y 17 bloques escritos por Claude (unas 120 palabras, todo texto de interfaz). Script de la comparación: [historial/gap.py](historial/gap.py).
- **Decisiones de Aitor:** volver a los títulos y etiquetas originales; las dos frases que salieron de la portada van a la entrada de Nosotras; el texto de interfaz sin equivalente de Kora se queda, aprobado.
- **Hecho:** todo el texto de Kora vuelve palabra por palabra; lo largo, dentro de ventanas. Protección automática con `npm run contenido` (detalle en el README, sección «Versión 4»): `contenido/kora.json` congela el texto, `contenido/interfaz.json` aprueba el texto que no es de Kora y `contenido/excluidos.json` registra lo quitado a propósito.
- **Regla nueva en `AGENTS.md`:** el texto de Kora no se reescribe ni se quita; si sobra a la vista, va a una ventana.
- **Interpretación a confirmar:** Aitor pidió «los títulos de v2 anteriores». Se entendió como los originales de Kora. Si eran los de la v2, cambian tres: Nosotras, Preparación y Contacto.

### Cómo se construyeron las versiones
Las v2, v3 y v4 se generaron con scripts que reordenan el HTML reutilizando el texto de Kora: [historial/](historial/). Son de un solo uso y dependen de rutas de la sesión; se guardan para poder auditar qué se hizo. La fuente de verdad es `index.html`.

## Lo que no se ha tratado o queda pendiente

Bloquea la captación (no mandar tráfico hasta resolverlo):
- Clave de Web3Forms en `CLAVE_FORMULARIO`: hoy el formulario no envía y lo dice.
- Política de privacidad, aviso legal y cookies, con sus enlaces (casilla del formulario y pie). Validar también la frase «Usaremos tus datos solo para responder a tu consulta.»

Datos que tiene que dar Kora (marcados como `<!-- Pendiente de Kora -->` en `index.html`):
- Nombres y foto de las dos maestras (choca con la regla «sin fotos por ahora» de `AGENTS.md`).
- Número de plazas.
- Respuestas a las dudas de compra: matrícula o permanencia, coste total, incorporación tardía, lengua de trabajo, convocatoria, cómo se reserva la plaza.
- Plazo de respuesta y si atienden por WhatsApp.
- Porcentaje de aprobadas y plazas, con fuente y periodo.

Decisiones abiertas:
- Petrer o Petrel y Comunidad o Comunitat Valenciana: la web usa «Petrer» y «Comunidad Valenciana», que es el texto de Kora.
- Quitar el noindex cuando la web pase a real.
- Prueba A/B de portada: se habló, no se hizo.
- Pantallas de 375 px (iPhone SE y mini): no cubiertas.
- Entrada en el vault de Aitor (`decisiones.md` del cliente): no se ha hecho; este archivo es el registro dentro del repo.
