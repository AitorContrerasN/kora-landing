// Comprueba la web en cada pantalla del proyecto y guarda capturas en capturas/<proyecto>/.
const { test, expect } = require('@playwright/test');
const fs = require('fs');
const path = require('path');

test('la web cabe y se puede usar en esta pantalla', async ({ page }, info) => {
  const carpeta = path.join('capturas', info.project.name);
  fs.mkdirSync(carpeta, { recursive: true });

  // Primero el banner de cookies, que es lo que ve quien llega por primera vez; después, la web sin él.
  await page.goto('/');
  await page.locator('[data-ck="configurar"]').click();
  await page.screenshot({ path: path.join(carpeta, 'cookies-configurar.png') });
  await page.reload();
  await page.screenshot({ path: path.join(carpeta, 'cookies.png') });
  await page.locator('[data-ck="rechazar"]').click();
  await page.evaluate(() => document.fonts.ready);

  // 1. Sin scroll horizontal: nada se sale del ancho de la pantalla.
  const desborde = await page.evaluate(() => {
    const ancho = document.documentElement.clientWidth;
    const fuera = [];
    // Un carril deslizable (overflow-x auto o scroll) puede tener hijos fuera a propósito.
    const enCarril = (el) => { for (let p = el.parentElement; p && p !== document.body; p = p.parentElement) { const o = getComputedStyle(p).overflowX; if (o === 'auto' || o === 'scroll') return true; } return false; };
    document.querySelectorAll('body *').forEach((el) => {
      if (enCarril(el)) return;
      const r = el.getBoundingClientRect();
      if (r.width > 0 && (r.right > ancho + 1 || r.left < -1)) {
        fuera.push(`${el.tagName.toLowerCase()}${el.id ? '#' + el.id : ''} (${Math.round(r.left)} a ${Math.round(r.right)} px)`);
      }
    });
    return { ancho, scroll: document.documentElement.scrollWidth, fuera: fuera.slice(0, 15) };
  });
  expect(desborde.fuera, `Elementos fuera del ancho de ${desborde.ancho} px`).toEqual([]);
  expect(desborde.scroll).toBeLessThanOrEqual(desborde.ancho);

  // 2. Safari en iPhone hace zoom al pulsar un campo con letra de menos de 16 px.
  const camposPequenos = await page.evaluate(() =>
    [...document.querySelectorAll('input:not([type=checkbox]):not([type=radio]):not([type=hidden]), textarea, select')]
      .filter((el) => parseFloat(getComputedStyle(el).fontSize) < 16)
      .map((el) => `${el.name || el.id || el.tagName.toLowerCase()}: ${getComputedStyle(el).fontSize}`)
  );
  expect(camposPequenos, 'Campos con letra < 16 px (Safari hará zoom al tocarlos)').toEqual([]);

  // 3. Zonas táctiles de menos de 44 px (mínimo de Apple). Solo avisa, no falla.
  if (info.project.use.isMobile) {
    const pequenos = await page.evaluate(() =>
      [...document.querySelectorAll('a, button, summary, input[type=checkbox], [role=tab]')]
        .filter((el) => {
          const r = el.getBoundingClientRect();
          return r.width > 1 && r.height > 1 && getComputedStyle(el).visibility !== 'hidden' && (r.height < 44 || r.width < 44);
        })
        .map((el) => `${(el.textContent || el.getAttribute('aria-label') || el.tagName).trim().replace(/\s+/g, ' ').slice(0, 40)} (${Math.round(el.getBoundingClientRect().width)}x${Math.round(el.getBoundingClientRect().height)})`)
    );
    if (pequenos.length) {
      info.annotations.push({ type: 'aviso', description: `${pequenos.length} zonas táctiles < 44 px: ${pequenos.join(' | ')}` });
      fs.writeFileSync(path.join(carpeta, 'zonas-tactiles-pequenas.txt'), pequenos.join('\n') + '\n');
    }
  }

  // 4. Capturas: primera pantalla (lo que se ve sin hacer scroll) y página completa.
  await page.screenshot({ path: path.join(carpeta, 'primera-pantalla.png') });
  await page.screenshot({ path: path.join(carpeta, 'pagina-completa.png'), fullPage: true });

  const alto = await page.evaluate(() => document.documentElement.scrollHeight);
  const vista = page.viewportSize();
  fs.writeFileSync(
    path.join(carpeta, 'medidas.txt'),
    `Viewport: ${vista.width}x${vista.height} CSS px\nAlto total de la página: ${alto} px\nPantallas de scroll: ${(alto / vista.height).toFixed(1)}\n`
  );
});
