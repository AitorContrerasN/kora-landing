// Congela el texto de Kora en contenido/kora.json a partir de un HTML.
// Uso: node tests/congelar-contenido.js <archivo.html> "<descripción de la fuente>"
// Solo se usa cuando Kora cambia su texto a propósito.
const { webkit } = require('@playwright/test');
const fs = require('fs');
const path = require('path');
const { SELECTOR, extraerEnPagina, estricta } = require('./contenido-utils');

(async () => {
  const [archivo, fuente] = process.argv.slice(2);
  if (!archivo) { console.error('Falta el archivo HTML'); process.exit(1); }
  const b = await webkit.launch();
  const p = await b.newPage();
  await p.goto('file://' + path.resolve(archivo));
  const { texto, bloques } = await p.evaluate(extraerEnPagina, SELECTOR);
  await b.close();
  const hoy = new Date().toLocaleDateString('sv-SE');
  fs.writeFileSync('contenido/kora.json', JSON.stringify({ fuente: fuente || archivo, fecha: hoy, texto: estricta(texto), bloques }, null, 1) + '\n');
  console.log(`contenido/kora.json: ${bloques.length} bloques congelados`);
})();
