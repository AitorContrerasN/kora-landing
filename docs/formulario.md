# Formulario de contacto

Estado a 2026-12-30: función propia en Vercel, sustituye a Web3Forms. Activa cuando se publique este cambio y exista `GMAIL_APP_PASSWORD` en Vercel.

## Qué es

El formulario de la sección Contacto. Lo que escribe la visitante llega como correo a kora.oposiciones@gmail.com. Al pulsar «Responder» en Gmail, la respuesta va a la persona que escribió.

## Flujo

```
Formulario (index.html) ─▶ /api/contacto (Vercel, París) ─▶ Gmail de Kora
        │                          │
        │                          └─ si falla: error, y la web invita a escribir por correo
        └─ medición: solo «enviado» o el tipo de error, sin datos personales
```

En texto: el formulario manda los datos a una función de la propia web, `api/contacto.js`. La función los comprueba y los envía con la cuenta de Gmail de Kora a ella misma. No guarda copia: los mensajes quedan solo en Gmail.

## Dónde corre y de qué depende

- **Vercel**, proyecto `kora-landing`. Se publica con el resto de la web.
- **Gmail:** contraseña de aplicación de kora.oposiciones@gmail.com, guardada en Vercel como variable `GMAIL_APP_PASSWORD` (Production y Preview). Nunca en el repositorio. Necesita la verificación en dos pasos activada.
- **`nodemailer`**, la librería que habla con Gmail (`package.json`). Es la única dependencia que se publica.

La contraseña de aplicación da acceso a todo el buzón. Si se sospecha que alguien la ha visto, se revoca en https://myaccount.google.com/apppasswords y se crea otra. Cambiar la contraseña de la cuenta de Google también la anula.

## Protección contra spam

Solo acepta envíos desde la propia web, con nombre, email válido y privacidad aceptada, y con longitudes máximas. Una casilla oculta (`botcheck`) descarta robots. No hay captcha ni límite por persona: si llega spam, el siguiente paso es una regla de límite de peticiones en el Firewall de Vercel.

## Cómo se ve cuando funciona y cuando falla

- **Funciona:** la web muestra el agradecimiento, llega el correo «Nuevo mensaje desde la web de Kora» y el registro de Vercel dice `contacto: enviado`.
- **Falla:** la web muestra «No se ha podido enviar» y GA4 recibe `engagement` con `formulario` y `error_envio`, si la persona aceptó las estadísticas.

Última ejecución y resultado: Vercel, proyecto `kora-landing`, Logs, filtro `/api/contacto`. El registro no contiene datos personales.

## Por dónde empezar si falla

1. Mira ese registro.
   - `falta GMAIL_APP_PASSWORD`: no está en Vercel, o se añadió después del último despliegue. Añádela y vuelve a desplegar.
   - `EAUTH 535`: Gmail no acepta la contraseña de aplicación. Crea otra y sustitúyela.
   - Otro código: suele ser un corte o un límite de envío de Gmail. Prueba más tarde.
2. Si el registro dice `enviado` y no hay correo, busca en Spam y en Enviados.
3. `npx playwright test tests/contacto.spec.js` comprueba la función con Gmail simulado.

En local, con `npm run servir`, el formulario siempre da error: ese servidor no ejecuta la función. Se prueba en la vista previa de Vercel.

## Si cambian los campos

Hay que actualizar a la vez `index.html`, la lista `CAMPOS` de `api/contacto.js` y `privacidad.html`.
