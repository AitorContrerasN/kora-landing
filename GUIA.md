# Cómo cambiar la web de Kora con ChatGPT (Codex)

Esta guía es para ti. No necesitas saber nada técnico: le pides los cambios a ChatGPT con tus palabras y él los hace. Trabajas sobre **tu propia copia** de la web, así que no puedes romper la de verdad. Cuando tengas los cambios listos, se los envías a Aitor y él los publica. Equivócate tranquila.

## La idea

```
Tu copia de la web  ──▶  le pides cambios a Codex  ──▶  los guardas en tu copia  ──▶  se los envías a Aitor  ──▶  Aitor los publica
```

Tres palabras que vas a ver (GitHub está en inglés):

- **GitHub**: la web donde se guarda el proyecto. Piensa en una carpeta compartida.
- **Fork**: tu copia personal del proyecto. Lo que cambies ahí no toca la web real.
- **Pull request (PR)**: una propuesta de cambios. Es como decir «mira lo que he cambiado, ¿lo aceptas?».

## Primera vez (unos 10 minutos, mejor con Aitor al lado)

1. **Crea tu cuenta de GitHub** en github.com, con tu email. Confirma el email que te llegará.
2. **Haz tu copia.** Abre el enlace del proyecto que te pase Aitor (será algo como `github.com/AitorContrerasN/kora-landing`). Arriba a la derecha pulsa **Fork** y luego el botón verde **Create fork**. Ya tienes tu copia: verás arriba tu nombre de usuario seguido de `/kora-landing`.
3. **Conecta ChatGPT con GitHub.** Entra en **chatgpt.com/codex**. La primera vez te pedirá conectar GitHub: acepta y, cuando GitHub pregunte a qué proyectos dar acceso, elige tu `kora-landing`.
4. **Prueba de que funciona.** En Codex, comprueba que está elegido tu `kora-landing` y escribe:

   > Lee el archivo AGENTS.md y explícame en tres frases sencillas qué es este proyecto y cómo vamos a trabajar.

   Si te responde hablando de la web de Kora, está todo listo.

## Cada vez que quieras cambiar algo

### Paso 1. Pon tu copia al día

Abre tu copia en GitHub (`github.com/<tu-usuario>/kora-landing`). Si aparece un aviso de que tu copia va por detrás («This branch is X commits behind»), pulsa **Sync fork** y luego **Update branch**. Si no aparece nada, ya está al día. Así trabajas siempre sobre la última versión de Aitor.

### Paso 2. Pide el cambio a Codex

Entra en chatgpt.com/codex, comprueba que está elegido tu `kora-landing` y escribe lo que quieres, con todo el detalle que puedas. Ejemplos:

> En la sección Próximo grupo, pon que empezamos el 13 de enero y que el horario es los martes de 17:00 a 20:00.

> Cambia el texto de la sección Nuestra mirada por este, exactamente como lo pego: …

> En Preguntas frecuentes, la respuesta a «¿Ofrecéis preparación online?» es: «De momento solo presencial, en Petrel».

> Te adjunto nuestra foto. Ponla en la sección Nosotras, en lugar del recuadro vacío.

Pulsa el botón para que **lo haga** (suele poner **Code**), no el de solo preguntar (**Ask**). Si te hace alguna pregunta, contéstale.

### Paso 3. Revisa lo que ha hecho

Al terminar te dirá en pocas frases qué ha cambiado. Si no es lo que querías, díselo ahí mismo: «No, la fecha va en la fila de Inicio, no en Horario».

### Paso 4. Guárdalo en tu copia

1. Cuando esté bien, pulsa **Create PR** en Codex. Te dará un enlace: ábrelo. Estás en GitHub, viendo la propuesta dentro de tu copia.
2. Baja y pulsa el botón verde **Merge pull request** y después **Confirm merge**. Ya está guardado en tu copia. (No te preocupes: esto solo cambia tu copia, no la web real.)

### Paso 5. Envíaselo a Aitor

1. Ve a la portada de tu copia (`github.com/<tu-usuario>/kora-landing`).
2. Pulsa **Contribute** y después **Open pull request**.
3. Escribe un título claro de lo que has cambiado (por ejemplo «Fecha y horario del próximo grupo») y pulsa **Create pull request**.
4. Mándale a Aitor el enlace de esa página, o simplemente dile que ya lo tiene. Él lo revisa y lo publica. Cuando lo haga, estará en koraoposiciones.com en un par de minutos.

## Consejos

- **Un tema cada vez.** Mejor un envío para las fechas y otro para la foto que todo junto: se revisa más fácil.
- **Los textos, pégalos tal cual** y dile «pon exactamente este texto».
- **No inventará datos.** Si falta información, dejará un hueco entre corchetes, como `[fecha de inicio]`, y te avisará.
- **Hay cosas que no hará**, como cambiar el dominio o conectar el formulario. Te dirá que eso lo hace Aitor: es normal.

## Si algo sale raro

- **Codex no encuentra el proyecto:** en chatgpt.com/codex, revisa que esté elegido tu `kora-landing`. Si no aparece en la lista, avisa a Aitor.
- **No ves el botón Contribute o te sale un aviso en rojo de conflicto:** no toques nada más y avisa a Aitor.
- **Te pide algo que no entiendes** (una contraseña, un permiso raro, instalar algo): no lo hagas y pregunta a Aitor.
- **Te has equivocado al guardar algo en tu copia:** no pasa nada. Pídele a Codex que lo deshaga, o avisa a Aitor. La web real no cambia hasta que él acepta.
