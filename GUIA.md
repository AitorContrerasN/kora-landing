# Cómo cambiar la web de Kora con ChatGPT (Codex)

Esta guía es para ti. No necesitas saber nada técnico: le pides los cambios a ChatGPT con tus palabras y él los hace. Tienes el mismo permiso que Aitor sobre la web: puedes preparar cambios, verlos antes de publicarlos y publicarlos tú misma. Nada se publica hasta que tú (o Aitor) pulsáis el botón de aceptar, así que equivócate tranquila.

## La idea

```
Le pides un cambio a Codex  ──▶  Codex prepara una propuesta  ──▶  miras la vista previa  ──▶  aceptas (Merge)  ──▶  sale en koraoposiciones.com
```

Tres palabras que vas a ver (GitHub está en inglés):

- **GitHub**: la web donde se guarda el proyecto. Piensa en una carpeta compartida entre Aitor y tú.
- **Pull request (PR)**: una propuesta de cambios. Es como decir «mira lo que he cambiado, ¿lo aceptamos?». Mientras no se acepta, la web real no cambia.
- **Merge**: aceptar la propuesta. Al hacerlo, el cambio se publica en la web en un par de minutos.

## Primera vez (unos 10 minutos, mejor con Aitor al lado)

1. **Acepta la invitación.** Aitor te ha invitado al proyecto. Te llegará un correo de GitHub: pulsa **View invitation** y luego **Accept invitation**. Si no lo encuentras, entra en `github.com/AitorContrerasN/kora-landing` con tu cuenta y verás el aviso arriba.
2. **Conecta ChatGPT con el proyecto.** Entra en **chatgpt.com/codex**. Si ya lo tenías conectado a tu copia antigua (la que tenía tu nombre de usuario delante), cambia el proyecto por `AitorContrerasN/kora-landing`. Si GitHub te pregunta a qué proyectos dar acceso, elige ese.
3. **Prueba de que funciona.** En Codex, comprueba que está elegido `AitorContrerasN/kora-landing` y escribe:

   > Lee el archivo AGENTS.md y explícame en tres frases sencillas qué es este proyecto y cómo vamos a trabajar.

   Si te responde hablando de la web de Kora, está todo listo.

Tu copia antigua (el fork) ya no hace falta y está desactualizada: no la uses para cambios nuevos, porque podrías devolver la web a una versión anterior. Puedes borrarla; no afecta a la web.

**Si trabajas con Claude (la app de escritorio) en lugar de Codex:** el flujo es el mismo. Pídele que lea `AGENTS.md`, `GUIA.md` y `docs/decisiones.md` del proyecto `AitorContrerasN/kora-landing` y que proponga cada cambio como un PR en una rama de ese proyecto. Para eso Claude necesita tener conectado GitHub; si te dice que no puede crear ramas o PR, avisa a Aitor.

## Cada vez que quieras cambiar algo

### Paso 1. Pide el cambio a Codex

Entra en chatgpt.com/codex, comprueba que está elegido `AitorContrerasN/kora-landing` y escribe lo que quieres, con todo el detalle que puedas. Ejemplos:

> En la sección Próximo grupo, pon que empezamos el 13 de enero y que el horario es los martes de 17:00 a 20:00.

> Cambia el texto de la sección Nuestro manifiesto por este, exactamente como lo pego: …

> En Preguntas frecuentes, la respuesta a «¿La preparación es presencial u online?» es: «De momento solo presencial, en Petrer».

> Te adjunto nuestra foto. Ponla en la sección Nosotras.

Pulsa el botón para que **lo haga** (suele poner **Code**), no el de solo preguntar (**Ask**). Si te hace alguna pregunta, contéstale.

### Paso 2. Revisa lo que ha hecho

Al terminar te dirá en pocas frases qué ha cambiado. Si no es lo que querías, díselo ahí mismo: «No, la fecha va en la fila de Inicio, no en Horario».

### Paso 3. Crea la propuesta y mira la vista previa

1. Cuando esté bien, pulsa **Create PR** en Codex. Te dará un enlace: ábrelo. Estás en GitHub, viendo la propuesta.
2. Espera un par de minutos. Abajo aparecerá un aviso de **Vercel** con un enlace (**Visit Preview** o **Details**). Ábrelo: es la web con tu cambio, pero todavía no es la de verdad.
3. Mírala sobre todo **en el móvil**: es donde la ve casi todo el mundo.

### Paso 4. Publícalo

- **Si está bien:** en la página de la propuesta, pulsa el botón verde **Merge pull request** y después **Confirm merge**. En un par de minutos estará en koraoposiciones.com.
- **Si tienes dudas:** no la aceptes. Mándale el enlace a Aitor y que la mire él. Lo mismo al revés: cuando Aitor prepare algo, te puede pedir que lo revises tú.

## Consejos

- **Un tema cada vez.** Mejor una propuesta para las fechas y otra para la foto que todo junto: se revisa y se deshace más fácil.
- **Los textos, pégalos tal cual** y dile «pon exactamente este texto».
- **No inventará datos.** Si falta información, dejará un hueco entre corchetes, como `[fecha de inicio]`, y te avisará. No publiques con huecos a la vista.
- **Hay cosas que no hará**, como cambiar el dominio o conectar el formulario. Te dirá que eso se hace fuera de Codex, desde las cuentas que lleva Aitor: es normal. Si lo necesitas, coméntalo con él.

## Si algo sale raro

- **Codex no encuentra el proyecto:** en chatgpt.com/codex, revisa que esté elegido `AitorContrerasN/kora-landing`. Si no aparece en la lista, avisa a Aitor.
- **El aviso de Vercel sale en rojo** o no aparece la vista previa: no aceptes la propuesta y avisa a Aitor.
- **Te sale un aviso en rojo de conflicto** o el botón de Merge está gris: no toques nada más y avisa a Aitor.
- **Te pide algo que no entiendes** (una contraseña, un permiso raro, instalar algo): no lo hagas y pregunta a Aitor.
- **Has publicado algo que no querías:** no pasa nada. Pídele a Codex que lo deshaga y acepta esa nueva propuesta, o avisa a Aitor.
