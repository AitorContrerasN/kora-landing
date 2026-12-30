// Función que envía el formulario (api/contacto.js), con Gmail simulado: no sale ningún correo.
const { test, expect } = require('@playwright/test');
const nodemailer = require('nodemailer');
const contacto = require('../api/contacto.js');

const BIEN = { Nombre: 'Ana', email: 'ana@example.com', Teléfono: '600000000', Mensaje: 'Hola', 'Acepta la política de privacidad': 'Sí' };
let correos, ajustes, fallo;
const original = nodemailer.createTransport;

test.beforeEach(() => {
  correos = []; fallo = null;
  process.env.GMAIL_APP_PASSWORD = 'abcd efgh ijkl mnop';
  const json = original.call(nodemailer, { jsonTransport: true });
  nodemailer.createTransport = (a) => { ajustes = a; return { sendMail: async (m) => { if (fallo) throw fallo; correos.push(JSON.parse((await json.sendMail(m)).message)); } }; };
});
test.afterEach(() => { nodemailer.createTransport = original; delete process.env.GMAIL_APP_PASSWORD; });

async function llamar(body, { method = 'POST', origin = 'https://koraoposiciones.com' } = {}) {
  const r = {};
  const res = { setHeader() {}, status(s) { r.estado = s; return this; }, json(j) { r.success = j.success; return this; } };
  await contacto({ method, body, headers: { host: 'koraoposiciones.com', origin } }, res);
  return [r.estado, r.success];
}

test('envía un correo a Kora que se puede responder', async () => {
  expect(await llamar(BIEN)).toEqual([200, true]);
  expect(correos.length).toBe(1);
  expect(correos[0].to[0].address).toBe('kora.oposiciones@gmail.com');
  expect(correos[0].replyTo[0]).toEqual({ name: 'Ana', address: 'ana@example.com' });
  expect(correos[0].text).toContain('Teléfono: 600000000');
  expect(correos[0].text).not.toContain('Situación');
  expect(ajustes.auth.pass).toBe('abcdefghijklmnop');
});

test('rechaza lo que no viene del formulario', async () => {
  expect(await llamar(BIEN, { method: 'GET' })).toEqual([405, false]);
  for (const origin of ['https://otra.com', null]) expect(await llamar(BIEN, { origin })).toEqual([403, false]);
  for (const mal of [undefined, 'texto', { ...BIEN, Nombre: ' ' }, { ...BIEN, email: 'ana' }, { ...BIEN, email: 'a@b.com, c@d.com' },
    { ...BIEN, Mensaje: 'x'.repeat(2001) }, { ...BIEN, Nombre: ['Ana'] }, { ...BIEN, 'Acepta la política de privacidad': undefined }]) {
    expect(await llamar(mal)).toEqual([400, false]);
  }
  expect(await llamar({ ...BIEN, botcheck: 'on' })).toEqual([200, true]); // robot: no se entera
  expect(correos).toEqual([]);
});

test('los saltos de línea no cuelan cabeceras ni campos', async () => {
  await llamar({ ...BIEN, Nombre: 'Ana\r\nBcc: otra@example.com' });
  expect(correos[0].bcc).toBeUndefined();
  expect(correos[0].replyTo[0].name).toBe('Ana Bcc: otra@example.com');
});

test('si falta la contraseña o Gmail falla, lo dice sin escribir datos personales', async () => {
  const registro = [];
  const antes = console.error;
  console.error = (...a) => registro.push(a.join(' '));
  try {
    fallo = Object.assign(new Error('ana@example.com'), { code: 'EAUTH', responseCode: 535 });
    expect(await llamar(BIEN)).toEqual([502, false]);
    delete process.env.GMAIL_APP_PASSWORD;
    expect(await llamar(BIEN)).toEqual([500, false]);
  } finally { console.error = antes; }
  expect(registro.length).toBe(2);
  expect(registro[0]).toContain('EAUTH 535');
  expect(registro.join()).not.toMatch(/ana@|Ana|600000000/);
});
