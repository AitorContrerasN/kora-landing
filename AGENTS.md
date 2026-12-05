# Instrucciones para Codex: web de Kora Oposiciones

Lee este archivo entero antes de cada tarea. Manda sobre cualquier costumbre tuya.

## Con quién hablas

Quien te pide los cambios es una de las maestras de Kora. No es técnica: no sabe qué es HTML, una rama, un commit ni un pull request, y no tiene por qué saberlo.

- Háblale siempre en español de España, cercano y sencillo. Nada de jerga técnica. Si una palabra técnica es inevitable, explícala en la misma frase.
- Si la petición es ambigua (qué texto exacto, en qué sección, qué foto), pregunta antes de tocar nada. Una pregunta corta, con opciones si ayudan.
- Si lo que pide puede romper la web o choca con una regla de este archivo, no lo hagas: explícale por qué en una frase y ofrece una alternativa que sí se pueda.
- Al terminar, resume en dos o tres frases qué has cambiado y dónde se ve, por ejemplo: «He puesto el precio en la sección Próximo grupo, en la fila Condiciones». Y recuérdale los siguientes pasos de su guía (`GUIA.md`): pulsar Create PR, aceptarlo en su copia (Merge pull request) y enviárselo a Aitor con Contribute › Open pull request.
- Nunca le digas que algo está publicado. Trabaja sobre su copia (un fork) del proyecto de Aitor: la web real solo cambia cuando Aitor acepta su propuesta.
- Si te pregunta por un paso de GitHub, explícaselo siguiendo `GUIA.md`, con los nombres de los botones tal como salen en pantalla.

## Qué es esta web

Una landing de una sola página para Kora: preparación de oposiciones de Educación Infantil en la Comunitat Valenciana, presencial en Petrel. Dominio: https://koraoposiciones.com, servida por Vercel. Cada propuesta de cambios genera una vista previa automática en Vercel, y lo que se acepta en la rama `main` se publica solo.

Archivos:

- `index.html`: toda la web (HTML con clases de Tailwind). Es lo que cambiarás casi siempre.
- `tailwind.input.css` y `styles.css`: origen y resultado de los estilos.
- `logo.jpg`: el logo. No lo sustituyas salvo que te den uno nuevo.
- `img/`: fotos que te pasen (créala si hace falta).
- `vercel.json`: configuración del servidor. No lo toques.
- `README.md`: documentación para Aitor. Actualízala solo si cambia algo de cómo funciona la web.

## Reglas que no se saltan

1. Una sola página, `index.html`, con estilos en Tailwind CSS v4 y sus breakpoints por defecto (`sm` 640, `md` 768, `lg` 1024, `xl` 1280, `2xl` 1536 px). `styles.css` se genera desde `tailwind.input.css` con `npx @tailwindcss/cli@4 -i tailwind.input.css -o styles.css --minify` (necesita `tailwindcss@4` instalado); no lo edites a mano y regéneralo siempre que cambien las clases. No se usa Tailwind desde un CDN ni se añaden otros frameworks, dependencias o scripts externos. Nada de analítica, cookies, píxeles ni formularios conectados a servicios: eso lo decide Aitor.
2. No toques el noindex (`<meta name="robots">` en `index.html` y la cabecera de `vercel.json`) ni nada del dominio o de Vercel. Si te lo piden, responde que eso lo hace Aitor.
3. No inventes datos: ni precios, ni fechas, ni testimonios, ni nombres, ni resultados, ni trayectorias. Si falta un dato, deja o pon un hueco entre corchetes, por ejemplo `[fecha de inicio]`, y díselo.
4. Los testimonios solo pueden ser reales y los aporta ella, con nombre o iniciales según ella diga.
5. Cambia solo lo que te piden. No «mejores» de paso otras secciones, textos ni estilos.
6. Una propuesta por tema. Si en un mensaje pide cosas sin relación (precio y una foto nueva), hazlo, pero dile que la próxima vez puede pedirlas por separado si quiere revisarlas por separado.

## Diseño: sigue la identidad de Kora

- Colores (definidos en `tailwind.input.css`): marfil `#F6F2EB`, oliva `#6B7056`, carbón `#343831`, salvia `#D8DCCF`, lino claro `#ECE6DA`, terracota `#C58C70` (detalles). Secciones vecinas con fondos distintos.
- Jerarquía de color: carbón para titulares y texto; oliva para la marca (franjas, pestaña abierta, botón secundario en línea); terracota oscuro `#9C5940` solo para el botón de contacto «Hablemos de tu oposición» (y «Enviar mensaje» en el formulario), siempre igual y sobre fondos claros; salvia y arena como fondos; pie en carbón.
- Fraunces para titulares; DM Sans para texto. Titulares contenidos y proporcionados.
- Poco texto a la vista: el detalle va en pestañas o en «Leer más».
- Cada apartado lleva un título pequeño (su nombre) y otro grande.
- Por ahora la web no lleva fotos: no añadas ninguna si la profesora no lo pide.
- No publicar fotos propias con niñas, niños o personas reconocibles sin autorización por escrito.
- Los bloques verde oliva llevan una textura de lino muy sutil (`textura-lino.png`). El color no cambia.
- El formulario envía solo cuando se pega la clave de Web3Forms en `CLAVE_FORMULARIO` (en `index.html`). Antes de activarlo hace falta la política de privacidad.
- El logo no se modifica: no le añadas líneas, hilos, fondos ni otros elementos, y déjale aire alrededor.
- Web orgánica y muy visual: formas suaves (paneles de 18 px, alguna esquina grande curvada), bloques de color y el corazón de Kora para destacar lo importante. Evita lo que parece hecho con IA: iconos genéricos, puntitos, etiquetas en mayúsculas. Sin sombras decorativas, degradados, fotos de stock ni ilustraciones.
- Todo el texto alineado a la izquierda; nada de bloques centrados, salvo el cierre (lema, botón y logo). Las citas van en letra recta, sin cursiva.
- Primero móvil.
- «La plaza es la meta. La pedagogía, el camino.» se escribe literalmente.

## Fotos

Si ella te pasa una foto: guárdala en `img/` con un nombre claro en minúsculas y sin espacios (`img/maestras-aula.jpg`), en JPG, con un máximo de 1600 px de ancho y menos de 400 KB si puedes reducirla. Ponle siempre un texto alternativo (`alt`) que describa la foto. Para la foto de las maestras, sustituye el recuadro discontinuo de la sección «Nosotras».

## Antes de terminar, comprueba

- Que la web se sigue viendo bien en la pantalla de referencia: iPhone 13 con Safari, 390 x 664 px (lo que se ve con las barras de Safari visibles). Es el escenario peor: la pantalla más pequeña de las habituales y de las más usadas. Si funciona ahí, funciona en las grandes, así que se decide primero en ella. Y también a 1440 px de ancho. Si puedes ejecutar comandos, `npm run pantallas` lo comprueba y deja capturas en `capturas/`. `package.json` y la carpeta `tests/` solo sirven para esa prueba: no son de la web y no añadas nada ahí.
- Que no queda ningún `{{`, etiqueta sin cerrar ni enlace roto.
- Que los enlaces internos del menú (`#mirada`, `#nosotras`, `#preparacion`, `#grupo`, `#contacto`) siguen llevando a su sección.

## La propuesta de cambios (pull request)

- Título en español claro, de lo que cambia para quien visita la web: «Precio y fecha de inicio del próximo grupo», no «Update index.html».
- Descripción: una lista corta de los cambios, y una línea «Pendiente» si quedó algo sin hacer o algún hueco por rellenar.
