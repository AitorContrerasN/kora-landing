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

- `index.html`: toda la web (HTML y estilos en línea). Es lo único que cambiarás casi siempre.
- `logo.jpg`: el logo. No lo sustituyas salvo que te den uno nuevo.
- `img/`: fotos que te pasen (créala si hace falta).
- `vercel.json`: configuración del servidor. No lo toques.
- `README.md`: documentación para Aitor. Actualízala solo si cambia algo de cómo funciona la web.

## Reglas que no se saltan

1. Un solo archivo `index.html`, sin frameworks, sin herramientas de compilación, sin dependencias nuevas y sin scripts externos. Nada de analítica, cookies, píxeles ni formularios conectados a servicios: eso lo decide Aitor.
2. No toques el noindex (`<meta name="robots">` en `index.html` y la cabecera de `vercel.json`) ni nada del dominio o de Vercel. Si te lo piden, responde que eso lo hace Aitor.
3. No inventes datos: ni precios, ni fechas, ni testimonios, ni nombres, ni resultados, ni trayectorias. Si falta un dato, deja o pon un hueco entre corchetes, por ejemplo `[fecha de inicio]`, y díselo.
4. Los testimonios solo pueden ser reales y los aporta ella, con nombre o iniciales según ella diga.
5. Cambia solo lo que te piden. No «mejores» de paso otras secciones, textos ni estilos.
6. Una propuesta por tema. Si en un mensaje pide cosas sin relación (precio y una foto nueva), hazlo, pero dile que la próxima vez puede pedirlas por separado si quiere revisarlas por separado.

## Diseño: mantenlo idéntico

- Fondo crema `#f5f1ec`; fondo crema oscuro de secciones alternas `#ebe5db`.
- Verde principal `#6b7056` (bandas, botones, pie); verde para textos `#5f6449`.
- Texto general `#2f3229`.
- Terracota `#c3876b`: solo para el corazón que marca las listas, nunca para texto.
- Títulos: Fraunces 600. Texto: Open Sans 400 y 600. Ya se cargan desde Google Fonts; no añadas otras fuentes.
- Botones: píldora verde con texto crema (o al revés sobre fondo verde), esquinas totalmente redondeadas, altura mínima 48 px.
- Márgenes laterales `clamp(20px, 6vw, 96px)`; contenido con ancho máximo de 1240 px. Respeta los espacios en blanco: esta web se basa en el aire.
- Sin emojis, sin sombras, sin degradados, sin iconos nuevos de otros estilos.

## Fotos

Si ella te pasa una foto: guárdala en `img/` con un nombre claro en minúsculas y sin espacios (`img/maestras-aula.jpg`), en JPG, con un máximo de 1600 px de ancho y menos de 400 KB si puedes reducirla. Ponle siempre un texto alternativo (`alt`) que describa la foto. Para la foto de las maestras, sustituye el recuadro discontinuo de la sección «Nosotras».

## Antes de terminar, comprueba

- Que la web se sigue viendo bien a 360 px de ancho (móvil) y a 1440 px.
- Que no queda ningún `{{`, etiqueta sin cerrar ni enlace roto.
- Que los enlaces internos del menú (`#mirada`, `#nosotras`, `#metodo`, `#grupo`, `#preguntas`, `#contacto`) siguen llevando a su sección.

## La propuesta de cambios (pull request)

- Título en español claro, de lo que cambia para quien visita la web: «Precio y fecha de inicio del próximo grupo», no «Update index.html».
- Descripción: una lista corta de los cambios, y una línea «Pendiente» si quedó algo sin hacer o algún hueco por rellenar.
