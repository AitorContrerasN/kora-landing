// Comprueba el consentimiento y los eventos que la web deja en el dataLayer.
// No carga GTM: en local solo carga con ?gtm=1. Especificación: docs/medicion.md
const { test, expect } = require('@playwright/test');

// gtag() mete objetos «arguments»: se pasan a lista para poder compararlos.
const leer = (page) => page.evaluate(() => window.dataLayer.map((e) =>
  Object.prototype.toString.call(e) === '[object Arguments]' ? [...e] : { ...e }));
const eventos = async (page, nombre) => (await leer(page)).filter((e) => e.event === nombre);
const consent = async (page) => (await leer(page)).filter((e) => Array.isArray(e) && e[0] === 'consent');
const pulsar = (page, sel) => page.locator(sel).first().evaluate((el) => el.click());
const boton = (page, q) => page.locator(`[data-ck="${q}"]`).click();

test('por defecto todo denegado, y ningún evento antes de responder', async ({ page }) => {
  await page.goto('/');
  await expect(page.locator('#cookies')).toBeVisible();
  const dl = await leer(page);
  expect(dl[0].slice(0, 2)).toEqual(['consent', 'default']);
  const { security_storage, ...resto } = dl[0][2];
  expect(new Set(Object.values(resto))).toEqual(new Set(['denied']));
  expect(dl.filter((e) => e.event)).toEqual([]);
  await page.keyboard.press('Escape');
  await page.keyboard.press('Escape');
  await expect(page.locator('#cookies')).toBeVisible();
});

test('aceptar: primero el consentimiento, luego cookie_consent_update, luego los eventos', async ({ page }) => {
  await page.goto('/');
  await boton(page, 'aceptar');
  await expect(page.locator('#cookies')).toBeHidden();
  const dl = await leer(page);
  const iUpdate = dl.findIndex((e) => Array.isArray(e) && e[1] === 'update');
  const iAviso = dl.findIndex((e) => e.event === 'cookie_consent_update');
  const iCmp = dl.findIndex((e) => e.engagement_type === 'cmp');
  expect(new Set(Object.values(dl[iUpdate][2]))).toEqual(new Set(['granted']));
  expect(iUpdate).toBeLessThan(iAviso);
  expect(iAviso).toBeLessThan(iCmp);
  expect(dl[iCmp].engagement_value).toBe('accept');

  // Al volver, no pregunta y el consentimiento ya está actualizado antes del aviso.
  await page.reload();
  await expect(page.locator('#cookies')).toBeHidden();
  const dl2 = await leer(page);
  expect(dl2[0][1]).toBe('default');
  expect(dl2[1][1]).toBe('update');
  expect(dl2[1][2].analytics_storage).toBe('granted');
  expect((await eventos(page, 'cookie_consent_update')).length).toBe(1);
});

test('rechazar: sigue denegado, pero los eventos salen', async ({ page }) => {
  await page.goto('/');
  await boton(page, 'rechazar');
  const c = await consent(page);
  expect(c.at(-1)[1]).toBe('update');
  expect(c.at(-1)[2].analytics_storage).toBe('denied');
  expect((await eventos(page, 'cookie_consent_update')).length).toBe(1);
  expect((await eventos(page, 'engagement'))[0].engagement_value).toBe('deny');
});

test('configurar y cambiar de opinión', async ({ page, context }) => {
  await page.goto('/');
  await boton(page, 'configurar');
  await page.locator('#ck-estadisticas').check();
  await boton(page, 'guardar');
  let c = (await consent(page)).at(-1)[2];
  expect(c.analytics_storage).toBe('granted');
  expect(c.ad_storage).toBe('denied');
  await context.addCookies([{ name: '_ga', value: 'x', url: page.url() }, { name: '_ga_4YNG821XB5', value: 'x', url: page.url() }]);

  await pulsar(page, '#abrir-cookies');
  await expect(page.locator('#ck-estadisticas')).toBeChecked();
  await boton(page, 'rechazar');
  c = (await consent(page)).at(-1)[2];
  expect(c.analytics_storage).toBe('denied');
  expect((await context.cookies()).map((x) => x.name)).toEqual(['kora_consent']);
  // Modo básico: al retirar el permiso, GA4 queda callado; al volver a darlo, se reactiva.
  const callado = () => page.evaluate(() => window['ga-disable-G-4YNG821XB5']);
  expect(await callado()).toBe(true);
  // Retirar el permiso no es otra página vista. Volver a darlo, sí.
  expect((await eventos(page, 'cookie_consent_update')).length).toBe(1);
  await pulsar(page, '#abrir-cookies');
  await boton(page, 'aceptar');
  expect(await callado()).toBe(false);
  const avisos = await eventos(page, 'cookie_consent_update');
  expect(avisos.length).toBe(2);
  // El segundo aviso limpia los parámetros del evento anterior: GTM los recuerda si no.
  expect('engagement_type' in avisos[1]).toBe(true);
  expect(avisos[1].engagement_type).toBeUndefined();
  expect(avisos[1].event_id).toBeTruthy();
});

test('el botón flotante aparece al responder y reabre las preferencias', async ({ page }) => {
  await page.goto('/');
  const flotante = page.locator('#cookies-flotante');
  await expect(flotante).toBeHidden();
  await boton(page, 'aceptar');
  await expect(flotante).toBeVisible();
  await page.reload();
  await flotante.click();
  await expect(page.locator('#cookies')).toBeVisible();
  await expect(page.locator('#ck-estadisticas')).toBeChecked();
  await page.locator('#ck-estadisticas').uncheck();
  await boton(page, 'guardar');
  await expect(page.locator('#cookies')).toBeHidden();
  expect((await consent(page)).at(-1)[2].analytics_storage).toBe('denied');
  await expect(flotante).toBeVisible();
  // No tapa la barra de contacto del móvil.
  await page.evaluate(() => document.getElementById('grupo').scrollIntoView({ behavior: 'instant' }));
  await page.waitForTimeout(600);
  const [b, f] = await page.evaluate(() => ['barra', 'cookies-flotante'].map((id) => document.getElementById(id).getBoundingClientRect().toJSON()));
  if (b.height) expect(f.bottom).toBeLessThanOrEqual(b.top);
});

test('contact y engagement llevan sus parámetros y no arrastran los del anterior', async ({ page }) => {
  await page.goto('/');
  await boton(page, 'aceptar');
  // Que los enlaces externos no saquen de la página durante la prueba.
  await page.evaluate(() => document.addEventListener('click', (e) => { if (e.target.closest('[data-contacto]')) e.preventDefault(); }));
  const n = await page.locator('[data-contacto]').count();
  for (let i = 0; i < n; i++) await page.locator('[data-contacto]').nth(i).evaluate((el) => el.click());
  const contactos = await eventos(page, 'contact');
  expect(contactos.map((e) => `${e.contact_method}:${e.contact_location}`)).toEqual(['email:contacto', 'instagram:cierre', 'email:cierre']);
  for (const e of contactos) { expect(e.engagement_type).toBeUndefined(); expect(e.event_id).toBeTruthy(); }

  await pulsar(page, '[data-medir="faq:horas"]'); // abre
  await pulsar(page, '[data-medir="faq:horas"]'); // cierra: no cuenta
  await pulsar(page, '[data-medir="perfil:ya_maestra"]');
  await pulsar(page, '[data-medir="preparacion:formacion"]'); // abierta por defecto: no cuenta
  await pulsar(page, '[data-medir="preparacion:temario"]');
  await pulsar(page, '[data-medir="cta:portada"]');
  await pulsar(page, '[data-medir="testimonio:paula"]');
  const eng = (await eventos(page, 'engagement')).filter((e) => !['modulo', 'cmp'].includes(e.engagement_type));
  expect(eng.map((e) => `${e.engagement_type}:${e.engagement_value}`)).toEqual(
    ['faq:horas', 'perfil:ya_maestra', 'preparacion:temario', 'cta:portada', 'testimonio:paula']);
  for (const e of eng) expect(e.contact_method).toBeUndefined();
  const ids = [...contactos, ...eng].map((e) => e.event_id);
  expect(new Set(ids).size).toBe(ids.length);
});

test('cada sección cuenta una vez al recorrer la página', async ({ page }) => {
  await page.goto('/');
  await boton(page, 'aceptar');
  const recorrer = async () => {
    const alto = await page.evaluate(() => document.documentElement.scrollHeight);
    for (let y = 0; y < alto; y += 250) {
      await page.evaluate((v) => window.scrollTo({ top: v, behavior: 'instant' }), y);
      await page.waitForTimeout(40);
    }
  };
  await recorrer();
  await recorrer();
  const vistos = (await eventos(page, 'engagement')).filter((e) => e.engagement_type === 'modulo').map((e) => e.engagement_value);
  expect(vistos.sort()).toEqual(['contacto', 'grupo', 'mirada', 'nosotras', 'para_quien', 'preguntas', 'preparacion', 'voces']);
});

test('formulario: inicio, errores y envío confirmado, sin datos personales', async ({ page }) => {
  // Función de envío simulada: primero falla y luego acepta. Ninguna prueba envía nada de verdad.
  const respuestas = [false, true];
  let envios = 0, recibido;
  await page.route('**/api/contacto', (r) => { recibido = r.request().postDataJSON(); return r.fulfill({ json: { success: respuestas[envios++] } }); });
  await page.goto('/');
  await boton(page, 'aceptar');
  const enviar = page.locator('#formulario [type=submit]');
  const medidos = async () => (await leer(page)).filter((e) => e.engagement_type === 'formulario' || e.contact_method === 'formulario')
    .map((e) => (e.event === 'contact' ? `contact:${e.contact_location}` : e.engagement_value));

  await enviar.click();
  expect(await medidos()).toEqual(['error_validacion']);
  await page.locator('#c-nombre').fill('Persona Prueba');
  await page.locator('#c-email').fill('persona@example.com');
  await page.locator('#c-tel').fill('600000000');
  await page.locator('#c-msg').fill('Mensaje secreto');
  await page.locator('#c-priv').check();
  await enviar.click();
  await expect(page.locator('#aviso')).toContainText('No se ha podido enviar');
  expect(await medidos()).toEqual(['error_validacion', 'inicio', 'error_envio']);
  await enviar.click();
  await expect(page.locator('#gracias')).toBeVisible();
  expect(await medidos()).toEqual(['error_validacion', 'inicio', 'error_envio', 'contact:contacto']);
  expect(envios).toBe(2);
  expect(recibido).toEqual({ Nombre: 'Persona Prueba', email: 'persona@example.com', Teléfono: '600000000', Mensaje: 'Mensaje secreto', 'Acepta la política de privacidad': 'Sí' });
  const contacto = (await eventos(page, 'contact'))[0];
  expect(contacto.engagement_type).toBeUndefined();
  expect(contacto.event_id).toBeTruthy();
  expect(JSON.stringify(await leer(page))).not.toMatch(/Persona|persona@|600000000|secreto/);
});
