# Medición de la web de Kora

Estado a 2026-12-30: la web mide desde el 2026-12-23, y el formulario, desde que se publique este cambio. El mismo 23 se pasó del modo de consentimiento avanzado al **básico**: sin permiso de estadísticas no se envía nada a GA4.

## Qué es

Un banner de cookies propio, que funciona como Cookiebot sin usarlo ni pagarlo, y tres eventos que cuentan qué hace la gente en la web y quién acaba escribiendo a Kora.

## Flujo

```
Visita ─▶ consentimiento por defecto: todo denegado
             │  (si ya respondió otro día, se actualiza aquí)
             ▼
         carga GTM (siempre), sin activar ninguna etiqueta
             │
             ▼
   banner: aceptar / rechazar / configurar
             │
             ├─ 1. gtag('consent','update', …)
             ├─ 2. dataLayer: cookie_consent_update ─▶ si hay permiso: GOOGLE - Tag (GA4) y page_view
             └─ 3. dataLayer: contact, engagement  ─▶ si hay permiso: GA4, mismo nombre
```

En texto: la web deniega todo antes de cargar GTM. GTM carga siempre. Cuando la visitante responde, primero se actualiza el consentimiento y después se avisa con `cookie_consent_update`, que GTM envía a GA4 como `page_view` solo si hay permiso de estadísticas. Desde ahí salen el resto de eventos, con la misma condición. Si ya había respondido en otra visita, ocurre lo mismo sin mostrar el banner.

## Consentimiento

La respuesta se guarda 12 meses en la cookie propia `kora_consent` (identificador, fecha, versión y categorías). Se cambia con el botón redondo de abajo a la izquierda, que aparece al responder, o desde «Cookies», en el pie. Los dos abren las preferencias con la elección guardada.

| Categoría | Señales de Google |
|---|---|
| Necesarias | `security_storage` (siempre concedida) |
| Preferencias | `functionality_storage`, `personalization_storage` |
| Estadísticas | `analytics_storage` |
| Marketing | `ad_storage`, `ad_user_data`, `ad_personalization` |

- **Si rechaza**, no se envía nada a GA4 (modo básico). Los eventos se quedan en el dataLayer. Lo garantizan dos cosas: las dos etiquetas de GTM exigen `analytics_storage` y la web activa `ga-disable-G-4YNG821XB5`, que calla a GA4 si ya estaba cargado cuando se retira el permiso.
- **Consecuencia:** GA4 solo cuenta a quien acepta. Los datos quedan por debajo de la realidad.
- **Si no responde**, no sale ningún evento.
- **Si retira el permiso**, se borran las cookies `_ga`. No se cuenta otra página vista. Si vuelve a aceptar, sí.
- Para volver a preguntar a todo el mundo (por ejemplo, si se añade una herramienta nueva), se sube `VERSION` en `index.html`.

Diferencias con Cookiebot: no hay registro central de consentimientos ni escaneo automático de cookies.

## Páginas legales

`aviso-legal.html`, `privacidad.html` y `cookies.html`. No cargan GTM ni muestran el banner, para poder leerlas antes de decidir. El enlace `./#preferencias-cookies` abre las preferencias en la web. Si cambia una cookie, un proveedor o la conservación de datos en GA4 (hoy 2 meses los eventos y 14 los datos de usuario), hay que actualizarlas. `VERSION` solo se sube si el cambio afecta a las cookies.

## Eventos

| dataLayer | GA4 | Parámetros |
|---|---|---|
| `cookie_consent_update` | `page_view` | |
| `contact` (evento clave) | `contact` | `contact_method`, `contact_location` |
| `engagement` | `engagement` | `engagement_type`, `engagement_value` |

Todos llevan `event_id`. Google lo envía en la petición con el nombre `evnid`.

`contact`: `email` en `contacto` o `cierre`; `instagram` en `cierre`. En estos dos cuenta el clic, no que el mensaje llegue a enviarse. `formulario` en `contacto` cuenta solo cuando Web3Forms confirma el envío, no al pulsar el botón.

| `engagement_type` | `engagement_value` | Cuándo |
|---|---|---|
| `modulo` | para_quien, voces, grupo, nosotras, preparacion, mirada, preguntas, contacto | Se ve media sección, o media pantalla si la sección es más alta. Una vez por carga |
| `cta` | menu, portada, para_quien, voces, grupo, preguntas, barra, faq_online | Clic en un botón o enlace que lleva a Contacto |
| `menu` | grupo, nosotras, preparacion, preguntas | Clic en el menú |
| `perfil` | primera_oposicion, ya_maestra, ya_opositado, otra_manera, inquietud | Abre una tarjeta de «¿Es Kora para ti?» |
| `testimonio` | paula, patri, raquel | Abre la reseña entera |
| `detalle` | horario, cuota, trayectoria | Abre esa ventana |
| `preparacion` | formacion, temario, programacion, situaciones, supuestos, defensa_oral, correcciones | Abre esa pestaña |
| `manifiesto` | opositar, infancia, innovacion, coherencia, identidad, tribu | Abre esa pestaña |
| `faq` | online, horas, nunca_opositado, individual_grupal, programacion_previa, misma_programacion, enfoque_compartido, escuela_viva, pruebas, temario_propio | Abre esa pregunta |
| `formulario` | inicio, error_validacion, error_envio | `inicio`: primer dato escrito o marcado, una vez por carga. `error_validacion`: cada intento de envío con algún campo mal. `error_envio`: Web3Forms falla o no responde |
| `cmp` | accept, deny | Primera respuesta con «Aceptar todas» o «Rechazar todas». `deny` se queda en el dataLayer: en modo básico no llega a GA4. Una elección a medida no se cuenta |

Cerrar algo, o pulsar lo que ya está abierto, no cuenta.

El formulario avisa a la medición con un evento interno del navegador, `kora:formulario`, que solo lleva el estado (`enviado`, `error_validacion` o `error_envio`). Nombre, email, teléfono y mensaje nunca pasan al dataLayer. Si la medición falla, el formulario sigue enviando.

Para medir un elemento nuevo basta con un atributo en el HTML: `data-medir="tipo:valor"`, `data-contacto="via:lugar"` o `data-modulo="nombre"`. No hay que tocar GTM.

## Dónde está cada cosa

- **Web** (`index.html`): el consentimiento y GTM, en la cabecera; el banner, al empezar el `<body>`; los eventos, en el último script.
- **GTM** `GTM-PZX7KRMW`, etiquetas `GOOGLE - Tag (GA4)` (activador `CMP - Respuesta`, prioridad 10) y `GA4 - Eventos` (activador `GA4 - Eventos`), las dos con `analytics_storage` obligatorio; variables `GA4 - ID`, `GA4 - Ajustes configuración`, `GA4 - Parámetros de evento`, `REGEX - Nombre eventos GA4` y cinco `DLV - …`. Detección automática de datos personales desactivada.
- **GA4** `G-4YNG821XB5` (propiedad 571449227): cuatro dimensiones de evento (`contact_method`, `contact_location`, `engagement_type`, `engagement_value`), `contact` como evento clave y medición mejorada desactivada.

Depende de Google (GTM y GA4). Si Google falla o un bloqueador lo impide, la web y el banner siguen funcionando; solo se pierden datos.

## Cómo se ve cuando funciona y cuando falla

- **Funciona:** al responder al banner, GA4 en tiempo real muestra `page_view`, y al pulsar el correo o enviar el formulario, `contact`. La última vez que entró un dato se ve en GA4, Informes, Tiempo real.
- **Normal:** si se rechaza, no aparece nada en GA4.
- **Falla:** tras aceptar, GA4 no recibe `page_view`, o recibe `engagement` sin parámetros.

## Por dónde empezar si falla

1. `npx playwright test tests/medicion.spec.js`: comprueba el orden del consentimiento y los eventos en el dataLayer.
2. Si pasa, el problema está en GTM: Vista previa con `http://127.0.0.1:4173/?gtm=1` (en local GTM solo carga con `?gtm=1`; esas pruebas llegan a GA4). Deben aparecer, en este orden, el consentimiento por defecto, la actualización y `cookie_consent_update`.
3. Si las etiquetas se activan pero no hay datos, revisa que `GA4 - ID` sea `G-4YNG821XB5`.

Las vistas previas de Vercel también cargan GTM y envían datos a GA4. Se distinguen por el nombre de host.

## Pendiente

- Web3Forms: guarda los envíos tres años por defecto. Si se acorta en los ajustes del formulario, actualizar `privacidad.html`.
- Web3Forms: revisar su contrato de tratamiento de datos (https://web3forms.com/dpa) y completar las cláusulas contractuales tipo de su sección 10. Después, añadir esa garantía a `privacidad.html`.
- El titular de los textos legales es provisional (Aitor). Al cambiarlo, actualizar `aviso-legal.html` y `privacidad.html`.
- Revisión de los textos legales por un profesional.
