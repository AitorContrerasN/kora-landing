// Utilidades compartidas por la prueba de contenido y el script que congela el texto de Kora.
const SELECTOR = 'h1,h2,h3,p,li,summary,button,dt,dd,blockquote,label,legend,figcaption,a,small';

// Se ejecuta dentro del navegador: devuelve el texto completo de la página y sus bloques.
// Incluye el texto de las ventanas (está en la página, oculto) y excluye scripts y estilos.
function extraerEnPagina(selector) {
  const copia = document.body.cloneNode(true);
  copia.querySelectorAll('script,style,dialog#modal').forEach((e) => e.remove());
  const bloques = [...new Set([...copia.querySelectorAll(selector)]
    .map((e) => e.textContent.replace(/\s+/g, ' ').trim())
    .filter((t) => t.length > 1))];
  return { texto: copia.textContent, bloques };
}

// Estricta: solo ignora espacios y saltos de línea. Sirve para exigir el texto de Kora palabra por palabra.
const estricta = (t) => t.replace(/\s+/g, '');
// Flexible: además ignora mayúsculas, comillas y puntuación. Sirve para reconocer recortes literales.
const flexible = (t) => t.toLowerCase().replace(/[\s«»"“”'.,;:¡!¿?()]/g, '');

module.exports = { SELECTOR, extraerEnPagina, estricta, flexible };
