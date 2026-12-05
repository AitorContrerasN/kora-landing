# Auditoría móvil de la landing (2026-12-05)

> Copia del informe que se hizo sobre la web publicada (commit `33853b1`, la v1). Los números de línea se refieren a ese `index.html`, no al actual. Qué se aplicó y qué se deshizo después está en [decisiones.md](decisiones.md). Versión visual del informe: artefacto privado de Aitor en claude.ai (https://claude.ai/artifact/R3xXqPrHyWaz8eDVRqfbQP); para que otra persona lo abra, Aitor tiene que compartirlo.


Fecha: 2026-12-05. Fuente: `index.html` y `tailwind.input.css` del repo (rama `web-nueva-kora`, commit `33853b1`), `AGENTS.md`, `README.md` y una captura de página completa a 360 px (360x12090, no guardada en el repo). Solo lectura: no he tocado el repo ni el navegador.

Medidas: las alturas salen de la captura a 360 px. Una «pantalla» son 664 px CSS (iPhone 13 con barras visibles). Ojo: la cabecera es fija (`sticky`, 64 px, línea 23), así que el hueco útil para contenido es de unos 600 px. A 390 px el texto parte en menos líneas; estimo que las secciones con mucho texto miden entre un 8 y un 12 % menos, y las piezas de tamaño fijo (botones, rejillas, paneles) casi lo mismo. Son estimaciones, no mediciones.

## Resumen

1. El formulario no envía: `CLAVE_FORMULARIO=''` (línea 88). Hoy toda visitante que lo rellene recibe un aviso de que no se ha enviado. Es el bloqueo número uno de la captación, más aún con tráfico desde el navegador interno de Instagram, donde `mailto:` funciona mal.
2. Lo que decide una inscripción (fecha, precio, horario, plazas) aparece en la pantalla 11 a 13 de unas 18. Antes hay unas 10 pantallas de manifiesto, trayectoria y método sin un solo dato práctico ni un CTA.
3. Entre el CTA de la portada (pantalla 1) y el siguiente (pantalla 13,5) no hay ninguna llamada a la acción. Y los CTA llevan a `#contacto`, cuyo primer campo queda justo fuera de la pantalla al llegar.
4. Hay mucha repetición: «escuela viva y activa» unas 9 veces, «desde cero» 5, el párrafo del temario propio casi literal 3 veces, «grupo reducido» o «presencial en Petrer» unas 8. La sección de preguntas frecuentes repite el método y deja sin responder las dudas de compra (plazas, permanencia, coste total, cómo se inscribe una).
5. Elementos que restan confianza: «Porcentaje de aprobados y plazas: [datos pendientes de Kora]» se ve publicado, la casilla de privacidad remite a una política que no existe y los enlaces legales del pie son texto sin enlace. Las fundadoras no tienen nombre ni foto.
6. Los titulares de sección son poéticos y no informan («Hay historias que no empiezan de cero.», «Antes de decidirte.»). Quien solo lee titulares, que en móvil es casi todo el mundo, no saca nada práctico salvo de «Empezamos en enero de 2027.».

## Inventario de secciones (orden actual)

| # | Sección (id) | Línea | Propósito | CTA | Visible / plegado | Alto a 360 px | Pantallas (664) | Empieza en pantalla |
|---|---|---|---|---|---|---|---|---|
| 0 | Cabecera fija | 23-28 | Logo y menú | Menú con 5 anclas | Menú plegado tras botón | 64 px | 0,1 | 1 |
| 1 | Portada (sin id) | 30-39 | Lema, subtítulo, «Presencial en Petrer, en grupo reducido.», tarjeta con cita | «Conoce nuestra preparación» (`#preparacion`) y «Hablemos de tu oposición» (`#contacto`) | Visible; «Por qué preparamos así» plegado | ~1.080 | 1,6 | 1 |
| 2 | Manifiesto (`#mirada`) | 40-41 | 5 principios pedagógicos | Ninguno | Acordeón de 5, el 01 abierto | ~790 | 1,2 | 2,7 |
| 3 | Nosotras (`#nosotras`) | 42 | Trayectoria de las dos maestras | Ninguno (enlaces a 2 cuentas de Instagram ajenas, dentro de una pestaña) | Rejilla de 8 hitos, uno abierto; bloque «Hace años / Hoy» visible | ~1.525 | 2,3 | 3,9 |
| 4 | Preparación (`#preparacion`) | 43 | Método por pruebas (7) | Ninguno | Intro con «Cómo organizamos la formación» plegado; 7 pestañas en acordeón con «Leer en detalle» dentro de cada una (tres niveles) | ~1.165 | 1,75 | 6,2 |
| 5 | Tribu (`#tribu`) | 44-46 | Aprendizaje cooperativo | Ninguno | Párrafo y cita visibles; «Así aprendemos juntas» plegado | ~650 | 1,0 | 8,0 |
| 6 | Para quién (sin id) | 47 | Autoidentificación (5 perfiles) | Ninguno | 5 acordeones cerrados | ~740 | 1,1 | 9,0 |
| 7 | Voces (sin id) | 48 | 3 reseñas de Google y hueco de resultados | Ninguno | Visible | ~1.295 | 1,95 | 10,1 |
| 8 | Próximo grupo (`#grupo`) | 49 | Fecha, lugar, horario, modalidad, dedicación, duración, precio y qué incluye | «Hablemos de tu oposición» (`#contacto`) | Datos visibles; «Ajuste de horario» y «Más allá de las sesiones presenciales» plegados | ~1.775 | 2,7 | 12,0 |
| 9 | Preguntas (`#preguntas`) | 50 | 10 preguntas frecuentes | Ninguno | 10 acordeones cerrados | ~980 | 1,5 | 14,7 |
| 10 | Contacto (`#contacto`) | 51-62 | Texto, correo, Instagram y formulario | Correo, Instagram, «Enviar mensaje» | Visible | ~1.415 | 2,1 | 16,2 |
| 11 | Cierre (sin id) | 63 | Lema, botón y logo | «Hablemos de tu oposición» (`#contacto`, hacia arriba) | Visible | ~360 | 0,5 | 18,3 |
| 12 | Pie | 65-68 | Datos, correo, Instagram, textos legales | 3 enlaces | Visible | ~250 | 0,4 | 18,8 |

Total: 12.090 px a 360 px, unas 18,2 pantallas de 664. A 390 px estimo entre 16 y 17 pantallas. Hitos: fecha de inicio, pantalla 12 (y 11 a 390 px); precio, pantalla 13 (en torno a 12); primer campo del formulario, pantalla 17 (en torno a 15 o 16).

## Hallazgos

### 1. El formulario no envía nada
- Dónde: `#formulario`, script de las líneas 85 a 105.
- Evidencia: `var CLAVE_FORMULARIO='';` (línea 88). Sin clave, al pulsar «Enviar mensaje» sale: «Tu solicitud todavía no se ha enviado: este formulario aún no está activo. Puedes escribirnos a koraoposiciones@gmail.com o por Instagram, en @kora.oposiciones.» (línea 98). Con clave, envía a `api.web3forms.com` por `fetch`. El código está bien montado (validación propia, campo trampa `botcheck`, botón desactivado mientras envía y mensaje de error con alternativa).
- Por qué importa: es la única vía de conversión que no saca a la visitante de la página. Quien llega desde Instagram navega dentro del navegador de la app, donde `mailto:` a menudo no abre nada útil, y quien rellena cinco campos y recibe un «no se ha enviado» difícilmente vuelve a intentarlo por otro canal.
- Recomendación: no dirigir tráfico a la página hasta pegar la clave de Web3Forms y publicar la política de privacidad (lo exige `AGENTS.md`). Hacer una prueba real de envío y de recepción en `koraoposiciones@gmail.com`, incluida la carpeta de spam.
- Prioridad: alta.

### 2. Lo decisivo llega tarde: fecha, precio y horario en la pantalla 12 o 13
- Dónde: portada (líneas 30-39) frente a `#grupo` (línea 49).
- Evidencia: la primera pantalla muestra «Oposiciones de Educación Infantil» (etiqueta de 15 px), el lema, «Una preparación rigurosa, personalizada y profundamente pedagógica que nace de la experiencia en la escuela pública, viva y activa.», «Presencial en Petrer, en grupo reducido.» y dos botones. «Empezamos en enero de 2027.» aparece hacia el píxel 7.415 y «200 € al mes.» hacia el 8.110.
- Por qué importa: la visitante de Instagram suele traer tres preguntas: cuándo empieza, cuánto cuesta y dónde es. Si las respuestas están a 12 pantallas, la mayoría no llega. Además, enseñar pronto precio, día y lugar filtra: los contactos que entran ya saben que encajan, y eso ahorra tiempo a Kora.
- Recomendación: en la primera pantalla, debajo del lema, una línea de datos con lo que ya está en la página: «Próximo grupo: enero de 2027 · martes de 17.30 a 20.30 · Petrer · 200 € al mes». Puede sustituir al subtítulo genérico, cuyo mensaje (escuela pública, viva y activa) se repite después muchas veces. Mantener el lema literal como H1, tal como pide `AGENTS.md`. Mover a más abajo, o quitar en móvil, la tarjeta salvia de la cita (unos 470 px, del píxel 668 al 1.140): es filosofía y empuja el contenido.
- Prioridad: alta.

### 3. Más de 11 pantallas sin un CTA
- Dónde: entre la portada (línea 34) y el botón de `#grupo` (línea 49).
- Evidencia: después de «Hablemos de tu oposición» en la portada, el siguiente CTA está hacia el píxel 9.050, ya en la pantalla 13,6. Manifiesto, Nosotras, Preparación, Tribu, Para quién y Voces no llevan ninguno.
- Por qué importa: los momentos de más intención son justo después de reconocerse («¿Es Kora para ti?») y después de leer testimonios. Ahí no hay a dónde ir, salvo volver arriba o abrir el menú.
- Recomendación: ver el sistema de CTA más abajo. Como mínimo, el botón principal tras «Para quién» y tras «Voces», y una barra fija inferior en móvil.
- Prioridad: alta.

### 4. Los CTA llevan a `#contacto`, pero el formulario queda fuera de la pantalla
- Dónde: `#contacto` (línea 51) y `.panel` del formulario (línea 52).
- Evidencia: la sección empieza hacia el píxel 10.065 y el panel del formulario hacia el 10.665, unos 600 px más abajo. Con la cabecera fija de 64 px y `scroll-margin-top:64px`, al tocar «Hablemos de tu oposición» se ven el titular, dos párrafos, el correo y el Instagram, pero ningún campo.
- Por qué importa: la visitante pulsa «Hablemos» y no ve dónde hablar. Es una fricción pequeña en el paso que más cuenta.
- Recomendación: en móvil, el formulario justo debajo del titular y de una sola frase. El texto «Te facilitaremos información…» y el bloque «También puedes escribirnos directamente» van después del botón «Enviar mensaje». Otra opción es anclar los botones a `#formulario` con su propio `scroll-margin-top` y un titular corto encima.
- Prioridad: alta.

### 5. Se ve un hueco sin rellenar: «[datos pendientes de Kora]»
- Dónde: sección Voces (línea 48), último párrafo.
- Evidencia: «Porcentaje de aprobados y plazas: [datos pendientes de Kora]», visible en la captura (píxel ~7.210).
- Por qué importa: en la sección de confianza, un corchete pendiente transmite que no hay datos que dar o que la web está a medias, y anula parte del efecto de las tres reseñas.
- Recomendación: quitarlo de la versión publicada hasta tener cifras reales y comprobables. Cuando las haya, ponerlas con su fuente y su periodo («de X opositoras acompañadas entre AAAA y AAAA, Y obtuvieron plaza»). No inventar.
- Prioridad: alta.

### 6. Privacidad y textos legales sin enlace
- Dónde: casilla `#c-priv` (línea 58) y pie (línea 68).
- Evidencia: «He leído y acepto la política de privacidad.» no enlaza a nada. El pie dice «Aviso legal · Privacidad · Cookies» como texto plano.
- Por qué importa: pedir que alguien acepte una política que no puede leer resta confianza en el momento de dejar sus datos y es un problema de cumplimiento (información básica de protección de datos junto al formulario y aviso legal de la LSSI). Al activar Web3Forms, los datos pasan por un tercero, que debe figurar en la política.
- Recomendación: publicar las páginas legales (o desplegables dentro de la misma página, para respetar lo de una sola página), enlazar «política de privacidad» en la casilla y añadir bajo el botón una línea de primera capa: responsable, finalidad («responder a tu consulta») y enlace. El texto legal lo debe validar quien lleve el cumplimiento; no lo he redactado.
- Prioridad: alta (bloquea la activación del formulario según `AGENTS.md`).

### 7. Con la clave puesta desaparecen el correo e Instagram del contacto
- Dónde: comentario y código de las líneas 85-89.
- Evidencia: «Con la clave puesta: envía de verdad y desaparecen el correo e Instagram del apartado «Contacto».» y `if(CLAVE_FORMULARIO&&directo)directo.remove();`.
- Por qué importa: el público vive en Instagram y muchas prefieren un mensaje directo a un formulario. Quitar esa alternativa en la sección de contacto reduce los canales justo donde la visitante decide. Solo quedarían en el pie, en texto pequeño.
- Recomendación: mantener el correo y, sobre todo, Instagram en la sección de contacto, debajo del formulario y con menos peso («¿Prefieres escribirnos por Instagram? @kora.oposiciones»). Cuestiona una decisión ya tomada en el código.
- Prioridad: media.

### 8. Repeticiones entre secciones
- Dónde: varias. Citas literales:
  - «escuela viva y activa» o variantes: portada («escuela pública, viva y activa», línea 33); Manifiesto 05 («una escuela viva y activa, en coherencia con el currículo, las aportaciones de la neurociencia y las necesidades de la infancia», línea 41); Nosotras, botón «Escuela viva» y panel («proyectos de escuela pública, viva y activa», línea 42); Preparación 01 («cómo funciona una escuela viva y activa», línea 43); preguntas 2, 3 y 5 (línea 50). La pregunta 5 repite literalmente la frase del Manifiesto 05 («en coherencia con el currículo, las aportaciones de la neurociencia y las necesidades de la infancia»).
  - «desde cero»: «Nuestra formación parte desde cero» (Preparación, plegado); preguntas 1 («parte desde cero»), 2 («comienzas desde cero»), 3 («Partimos de cero») y 5 («Partiremos de cero»).
  - Temario propio: Preparación 02 («Dispondrás de un temario de elaboración propia, actualizado y fundamentado, que incorpora situaciones y experiencias reales de escuela vinculadas a los contenidos de cada tema»); pregunta 4 (casi igual, «rigurosamente fundamentado»); pregunta 7 («Además, te proporcionamos un temario de elaboración propia, actualizado y fundamentado, que incorpora situaciones y experiencias reales de escuela vinculadas a los contenidos de cada tema», copia literal de Preparación 02); cuota («Dotación de temario propio»).
  - Grupo reducido, presencial y Petrer: portada («Presencial en Petrer, en grupo reducido.»), Tribu plegado («Trabajamos en un grupo reducido…»), Grupo («Presencial, grupo reducido», «Genion Lab, espacio de coworking en Petrer», «Limitamos el número de plazas…»), cuota («Aprendizaje compartido en grupo reducido»), preguntas 8 y 10, pie.
  - Duración: «más de un curso escolar» en Preparación (plegado), Grupo («Más de un curso escolar») y pregunta 3.
  - Horas y trabajo fuera del aula: Grupo («12 horas presenciales al mes» y «Más allá de las sesiones presenciales»), Preparación 07 («una parte importante de nuestra dedicación tiene lugar fuera de las sesiones presenciales») y pregunta 9 («12 horas mensuales. A ellas se suma nuestro trabajo…»).
  - Horario dos veces seguidas: «Martes, de 17.30 a 20.30» y, en el plegado «Ajuste de horario», «Día y hora de preparación: martes, de 17.30 a 20.30…».
  - Las pruebas, tres veces: 7 pestañas de Preparación, lista «Las pruebas» de la cuota y pregunta 7 («temario, supuestos prácticos, programación, situaciones de aprendizaje y defensa oral»).
  - Cooperación: sección Tribu, «Para quién» 4 («compartir el proceso con otras compañeras»), preguntas 8 y 10 («dinámicas de trabajo cooperativo»).
  - Historia de las fundadoras, tres veces en la misma sección: «Kora nace de una trayectoria compartida…», hito 2008 («Nuestra historia comenzó preparando juntas nuestras propias oposiciones»), bloque «Hace años preparamos juntas nuestras oposiciones. Hoy nos unimos para acompañarte en las tuyas.» y hito «Hoy nace Kora».
  - Criterio o identidad propia: cita de portada («tu discurso deja de ser aprendido y empieza a ser propio»), Manifiesto 01 y 05, «Para quién» 4, preguntas 3 y 5.
  - Lema: H1 de portada y H2 del cierre (más `og:title`). Este es intencionado y aceptable.
- Por qué importa: en móvil cada repetición cuesta scroll y atención. La sensación es de mucho texto que dice lo mismo, y las preguntas frecuentes, que deberían resolver objeciones de compra, se gastan en reafirmar el método.
- Recomendación: un sitio para cada idea. Escuela viva y activa: Manifiesto (y una mención en portada). Temario: Preparación 02 (en las preguntas, una línea con enlace al apartado). Horario: una sola fila («Martes, de 17.30 a 20.30 (ajustable 15 minutos)») y quitar el plegado. Fusionar Tribu dentro del Manifiesto o de Preparación. Quitar el bloque «Hace años / Hoy» o el hito «Hoy nace Kora», porque dicen lo mismo. Recortar las preguntas 4, 5 y 7, que repiten el método.
- Prioridad: media.

### 9. Las preguntas frecuentes no responden a las dudas de compra
- Dónde: `#preguntas` (línea 50).
- Evidencia: de las 10 preguntas, 6 tratan del enfoque o del método (2, 3, 4, 5, 6 y 7). Ninguna responde a cuántas plazas hay, si hay matrícula o permanencia, cuánto cuesta en total (son «más de un curso escolar» a 200 € al mes), qué pasa si una se incorpora más tarde, en qué lengua se trabaja, para qué convocatoria se prepara, cómo se reserva la plaza o qué ocurre después de escribir.
- Por qué importa: esas son las objeciones que frenan el contacto o lo convierten en una pregunta que podría haberse resuelto en la web. Una pregunta de compra resuelta da confianza para dar el paso.
- Recomendación: pedir a Kora las respuestas reales (no inventarlas) y poner esas preguntas primero. Bajar o quitar las que repiten el método. Cerrar la sección con el botón principal.
- Prioridad: media.

### 10. La portada pone el CTA secundario por delante del principal
- Dónde: línea 34.
- Evidencia: en el código y en móvil (los dos botones a ancho completo, `.boton{width:100%}` por debajo de 640 px), «Conoce nuestra preparación» va encima de «Hablemos de tu oposición».
- Por qué importa: el primer botón que ve el pulgar lleva a seguir leyendo y no a contactar. Dos botones del mismo tamaño compiten entre sí.
- Recomendación: el principal primero. El secundario, convertido en enlace de texto y apuntando a lo que más se busca: «Ver fechas y precio» (`#grupo`) en lugar de `#preparacion`.
- Prioridad: media.

### 11. Titulares que no informan
- Dónde: H2 de todas las secciones.
- Evidencia: «Preparar una oposición. Construir una mirada.», «Hay historias que no empiezan de cero.», «De la escuela real a tu oposición.», «Tu oposición es personal. El camino es compartido.», «Quienes han recorrido este camino.», «Antes de decidirte.», «Hablemos. Nos gustaría conocerte.». Solo «¿Es Kora para ti?» y «Empezamos en enero de 2027.» dicen algo concreto.
- Por qué importa: en móvil se lee en diagonal, de titular en titular. Con estos titulares, quien escanea no se lleva ni quiénes son, ni qué incluye, ni cuánto cuesta.
- Recomendación: que el título pequeño o el grande lleve el dato y el otro la frase poética. Por ejemplo, la etiqueta «Nosotras» podría ser «Dos maestras de la escuela pública desde 2009» y el H2 de Preparación podría nombrar las pruebas. El tono de marca se mantiene; solo se reparte mejor.
- Prioridad: media.

### 12. Nosotras: mucha altura, sin nombres ni foto
- Dónde: `#nosotras` (línea 42).
- Evidencia: 2,3 pantallas. 8 botones de hito (rejilla de 2 columnas, unos 350 px) más un panel abierto, más el bloque «Hace años / Hoy» (unos 420 px). No aparece el nombre de ninguna de las dos maestras ni hay foto (el recuadro previsto no está; `AGENTS.md` dice que por ahora no hay fotos y el `README.md` lo da por pendiente).
- Por qué importa: en un servicio de acompañamiento de más de un año con dos personas, la confianza depende de saber quién te va a preparar. Los datos fuertes («9,7 y 10», «+12 años formando docentes», «6 años preparando oposiciones») ya están en los botones, pero su explicación queda escondida tras un toque.
- Recomendación: nombres y foto de las dos en cuanto Kora los facilite. Es la mejora de confianza más barata, y cuestiona la regla de «sin fotos por ahora». Mostrar 3 o 4 hitos clave como texto visible y dejar el resto plegado. Quitar el bloque «Hace años / Hoy», que repite el hito 2008 y el hito «Hoy». Ojo: los enlaces a `@maestras_con_m` y `@con_mirada_de_maestra` sacan a la visitante hacia otras cuentas; son buena prueba social, pero conviene no ponerlos en un punto donde compitan con el contacto.
- Prioridad: media.

### 13. Tres niveles de plegado en Preparación
- Dónde: `#preparacion` (línea 43) y script de pestañas (líneas 107-118).
- Evidencia: plegado de la introducción («Cómo organizamos la formación»), 7 pestañas en acordeón y, dentro de cada una, otro «Leer en detalle». «Nuestra formación parte desde cero y se desarrolla a lo largo de más de un curso escolar» (dato relevante de compromiso) está en el primer plegado.
- Por qué importa: plegar es correcto para el detalle pedagógico, que solo leerán las muy interesadas. Pero tres niveles anidados obligan a muchos toques y hacen difícil saber qué se ha leído. Además, el script hace `scrollIntoView()` sobre el botón cuando queda por encima de los 64 px (línea 116), y los botones no tienen `scroll-margin-top`, así que es probable que el botón tocado quede tapado por la cabecera fija. No lo he podido comprobar en el navegador.
- Recomendación: quitar el plegado de la introducción y llevar la frase de «más de un curso escolar» a Próximo grupo, donde ya está la duración. Dejar dos niveles: pestaña y «Leer en detalle». Añadir `scroll-margin-top` a los botones de `.pest`.
- Prioridad: baja.

### 14. «Para quién» llega tarde y esconde el texto
- Dónde: sección sin id, línea 47.
- Evidencia: empieza en la pantalla 9. Los 5 perfiles son acordeones cerrados; el titular se entiende solo («Si es tu primera oposición.»), pero la respuesta («Y necesitas comprender…») está plegada.
- Por qué importa: es la sección que mejor responde a «¿esto es para mí?», la pregunta de quien llega en frío, y las dos situaciones del público (primera vez o repetidora) están ahí. Al tenerla en la pantalla 9, mucha gente no la ve.
- Recomendación: subirla a justo después de la portada, con los perfiles abiertos o como lista visible de 3 o 4 frases cortas, y poner el botón principal al final.
- Prioridad: media.

### 15. El botón del cierre lleva hacia arriba
- Dónde: línea 63.
- Evidencia: el cierre (lema, «Hablemos de tu oposición» y logo) va después del formulario, y su botón lleva a `#contacto`, unas 2 pantallas más arriba.
- Por qué importa: es un CTA que retrocede. Quien ha bajado hasta aquí sin rellenar el formulario probablemente prefiere otro canal.
- Recomendación: en el cierre, sustituir el botón por la alternativa directa («Escríbenos por Instagram» y el correo), o mover el cierre antes del contacto. Cuestiona la regla de `AGENTS.md` «el cierre (lema, botón y logo)».
- Prioridad: baja.

### 16. El menú móvil no ayuda a convertir
- Dónde: líneas 25-27.
- Evidencia: el menú tiene 5 anclas («Nuestro manifiesto», «Nosotras», «Preparación», «Próximo grupo», «Contacto»), todas con el mismo estilo. No hay ancla a las preguntas frecuentes ni botón de contacto en la cabecera. El primer elemento es el manifiesto, lo menos práctico.
- Por qué importa: quien abre el menú suele buscar algo concreto: precio, fechas o contacto. «Contacto» se pierde al final de la lista, con el mismo peso que el resto.
- Recomendación: ordenar el menú según la intención: «Próximo grupo y precio», «Nosotras», «Preparación», «Preguntas», y «Hablemos de tu oposición» como botón terracota al final. Valorar un botón pequeño de contacto en la cabecera móvil si no se usa la barra fija inferior (no las dos cosas).
- Prioridad: baja.

### 17. Próximo grupo: 2,7 pantallas y detalles menores
- Dónde: `#grupo` (línea 49).
- Evidencia: rejilla de 6 datos, dos plegados («Ajuste de horario» para una sola frase y «Más allá de las sesiones presenciales»), la cuota con 8 puntos en tres bloques y el botón. Lo que incluye la cuota repite las 7 pestañas de Preparación. No hay número de plazas (pendiente) ni enlace al mapa de Genion Lab.
- Por qué importa: es la sección más cercana a la decisión y la más larga. El precio queda en la mitad de la sección, tras la rejilla.
- Recomendación: subir el precio a la rejilla («200 € al mes») para que fecha, horario, lugar y precio se lean en una sola pantalla. Condensar «La cuota incluye» en una o dos líneas, porque el detalle ya está en Preparación. Quitar el plegado de horario. Añadir el número de plazas cuando Kora lo dé, que es el único argumento de urgencia legítimo que tiene la página. Enlazar «Genion Lab» a su ubicación en mapas.
- Prioridad: media.

### 18. Formulario: campos y mensaje final
- Dónde: líneas 52-62 y 103.
- Evidencia: Nombre (obligatorio), Email (obligatorio), Teléfono (opcional), un área de texto de 5 filas «¿En qué momento de la preparación estás?» (opcional), casilla «Me interesa una futura modalidad íntegramente online.» y casilla de privacidad (obligatoria). Al enviar con éxito, el aviso aparece en línea bajo el botón y el formulario se vacía. El párrafo `#gracias` (línea 62) no se usa nunca: está oculto y solo se mostraría con `:target`.
- Por qué importa: la fricción es razonable (2 campos obligatorios y casilla). El área de texto abierta es la pregunta más difícil de contestar desde el móvil y es la que más ayuda a Kora a cualificar. La casilla del online, aunque sirve para medir demanda, añade una decisión en el momento de enviar a alguien que busca lo presencial. El mensaje final no dice cuándo responderán ni por qué canal.
- Recomendación: cambiar el área de texto por una elección de un toque («Es mi primera oposición», «Ya he opositado», «Ya trabajo como maestra»), más un campo de texto opcional y corto. Mantener el teléfono opcional y, si Kora contesta por WhatsApp, decirlo en la etiqueta («Teléfono, si prefieres que te escribamos por WhatsApp»). Mover la casilla del online al final, o dejarla solo en la pregunta frecuente. En el mensaje de éxito, decir el plazo real de respuesta (dato de Kora) y ofrecer Instagram mientras tanto. Ocultar el formulario tras el envío para que el éxito no pase desapercibido. Borrar `#gracias` o usarlo como estado de éxito; servirá también para medir conversiones cuando Aitor decida la analítica.
- Prioridad: media.

### 19. Coherencia de datos y documentación
- Dónde: `<title>` y metadatos (líneas 7-14), pie (línea 66), `AGENTS.md` y `README.md`.
- Evidencia: la página dice «Comunidad Valenciana»; el nombre oficial es «Comunitat Valenciana» (el encargo usa este). `AGENTS.md` y `README.md` dicen «Petrel»; la web, «Petrer». El `README.md` dice que el botón del formulario es `type="button"` y que la web usa Open Sans; en el código el botón es `type="submit"` con envío a Web3Forms preparado y la fuente es DM Sans.
- Por qué importa: poco para la captación; algo para la búsqueda local y bastante para la deuda de comprensión (la documentación ya no describe lo que hay).
- Recomendación: decidir una forma (Petrer o Petrel, Comunitat o Comunidad) y usarla en todo. Actualizar el `README.md` con el estado real del formulario y de las fuentes.
- Prioridad: baja.

## Propuesta de orden de secciones para móvil

Criterio: primero responder «¿qué es, para quién, cuándo, cuánto y dónde?», después dar confianza y, por último, la profundidad pedagógica para quien la quiera. Las estimaciones de altura son aproximadas.

1. Portada: etiqueta, lema (H1 literal), línea de datos («Próximo grupo: enero de 2027 · martes de 17.30 a 20.30 · Petrer · 200 € al mes»), una frase de propuesta, botón principal y enlace «Ver fechas y precio». Sin la tarjeta de la cita en móvil. Cabe en una pantalla.
2. Para quién: 3 o 4 perfiles visibles en frases cortas y botón principal al final.
3. Voces: las 3 reseñas, sin el hueco de datos. Si hay perfil de Google, enlace «Ver reseñas en Google». Botón principal.
4. Próximo grupo: rejilla con precio dentro, número de plazas cuando lo haya, cuota resumida y botón principal.
5. Nosotras: nombres y foto, 3 o 4 hitos visibles, resto plegado. Sin el bloque «Hace años / Hoy».
6. Preparación: 7 pestañas con «Leer en detalle», sin el plegado de la introducción.
7. Nuestra mirada: Manifiesto y Tribu fusionados, con la cita que hoy está en la portada.
8. Preguntas frecuentes: primero las de compra y después las de método, sin repeticiones. Botón principal.
9. Contacto: titular, formulario primero y alternativas (Instagram y correo) debajo.
10. Cierre (lema y logo, con Instagram en lugar del botón) y pie con enlaces legales reales.

Calculo que quitar la tarjeta de la portada, el bloque «Hace años / Hoy», el plegado de horario, la fusión de Tribu y las preguntas repetidas deja la página en unas 14 o 15 pantallas a 360 px. Lo importante, sin embargo, es que fecha y precio pasan de la pantalla 12 a la 1, y el primer CTA intermedio de la pantalla 13 a la 2 o 3.

## Propuesta de sistema de CTA

- Un solo CTA principal en toda la página: «Hablemos de tu oposición», terracota, siempre igual (respeta `AGENTS.md`). Destino: el formulario (`#formulario` o un ancla justo encima), no el inicio de `#contacto`.
- Dónde: portada; tras «Para quién»; tras Voces; en Próximo grupo; tras las preguntas frecuentes. Cinco apariciones, separadas cada 2 o 3 pantallas.
- Barra fija inferior en móvil con el mismo botón (y, si cabe, «Enero 2027 · 200 €/mes» en texto pequeño). Aparece al pasar el botón de la portada y se oculta cuando el formulario está en pantalla. Son unas líneas de JavaScript propio, sin dependencias, así que cumple la regla 1. Aviso: con la cabecera fija de 64 px más una barra de unos 72 px, el hueco útil baja a unos 530 px de 664. Para compensar, conviene que la cabecera se oculte al bajar y reaparezca al subir, o que deje de ser fija en móvil. Esto cuestiona la cabecera fija actual.
- CTA secundario, siempre como enlace de texto y nunca como botón que compita: «Ver fechas y precio» en la portada; «Escríbenos por Instagram» (@kora.oposiciones) y el correo junto al formulario, en el cierre y en el pie.
- Quitar: el botón «Conoce nuestra preparación» como botón; el botón del cierre que lleva hacia arriba; y la eliminación automática de correo e Instagram al activar el formulario.
- Menú: «Hablemos de tu oposición» como último elemento, destacado como botón.

## Dudas y lo que no he podido comprobar

1. No he medido en un navegador. Las alturas salen de la captura a 360 px y la conversión a 390 px es una estimación (entre un 8 y un 12 % menos en bloques de texto). La captura se tomó con el primer panel de cada grupo de pestañas abierto, que es el estado inicial que fija el script (`abrir(0)`).
2. No he comprobado el comportamiento real de `scrollIntoView` con la cabecera fija (hallazgo 13), ni cómo se comportan `mailto:` y el envío por `fetch` dentro del navegador de Instagram en iOS. Lo que digo de `mailto:` en ese navegador es una tendencia conocida, no una prueba hecha aquí.
3. No sé si Kora tiene clave de Web3Forms, política de privacidad redactada, perfil de Google con las reseñas enlazable, número de plazas, condiciones de matrícula o permanencia, plazo de respuesta ni si atiende por WhatsApp. Varias recomendaciones dependen de esos datos y no he inventado ninguno.
4. No sé qué parte del tráfico es primera vez y qué parte repetidora, ni si llega en frío (anuncios) o en caliente (seguidoras). Si casi todo viene de seguidoras que ya conocen a las maestras, el orden propuesto puede subir Nosotras menos y Próximo grupo más.
5. La lengua de trabajo y la convocatoria objetivo son preguntas habituales en oposiciones de la Comunitat Valenciana. Las propongo como preguntas frecuentes, pero no he verificado los requisitos lingüísticos ni las fechas de convocatoria.
6. No he valorado contraste de color ni accesibilidad en detalle; el código tiene una buena base (enlace para saltar al contenido, `aria-expanded`, foco atrapado en el menú, errores asociados a los campos).
7. Reglas de `AGENTS.md` que estas recomendaciones cuestionan de forma explícita: «sin fotos por ahora» (hallazgo 12), «el cierre (lema, botón y logo)» (hallazgo 15), el principio «poco texto a la vista, el detalle en pestañas», que es bueno para el método pero no debería esconder datos de decisión (hallazgos 13, 14 y 17), y la cabecera fija si se añade la barra inferior. La regla de no añadir analítica se mantiene: la decide Aitor.
