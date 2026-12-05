// Comprueba que la web conserva el texto de Kora palabra por palabra
// y que todo texto que no es de Kora está aprobado en contenido/interfaz.json.
const { test, expect } = require('@playwright/test');
const fs = require('fs');
const { SELECTOR, extraerEnPagina, estricta, flexible } = require('./contenido-utils');

const kora = JSON.parse(fs.readFileSync('contenido/kora.json', 'utf8'));
const excluidos = JSON.parse(fs.readFileSync('contenido/excluidos.json', 'utf8'));
const interfaz = JSON.parse(fs.readFileSync('contenido/interfaz.json', 'utf8'));

test('el texto de Kora está entero y no hay texto sin aprobar', async ({ page }, info) => {
  test.skip(info.project.name !== 'iphone-13-safari', 'basta con una pantalla');
  await page.goto('/');
  const { texto, bloques } = await page.evaluate(extraerEnPagina, SELECTOR);

  const pagina = estricta(texto);
  const quitados = new Set(excluidos.map((e) => estricta(e.texto)));
  const faltan = kora.bloques.filter((b) => !quitados.has(estricta(b)) && !pagina.includes(estricta(b)));
  expect.soft(faltan, 'Texto de Kora que falta o ha cambiado').toEqual([]);

  const koraFlex = flexible(kora.texto);
  const aprobados = new Set(interfaz.map((e) => flexible(e.texto)));
  const nuevos = bloques.filter((b) => !koraFlex.includes(flexible(b)) && !aprobados.has(flexible(b)));
  expect.soft(nuevos, 'Texto que no es de Kora y no está en contenido/interfaz.json').toEqual([]);
});
