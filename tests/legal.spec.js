// Páginas legales: se leen, caben en la pantalla, se enlazan entre sí y no miden nada.
const { test, expect } = require('@playwright/test');
const path = require('path');
const fs = require('fs');

for (const [archivo, titulo] of [['aviso-legal', 'Aviso legal'], ['privacidad', 'Política de privacidad'], ['cookies', 'Política de cookies']]) {
  test(`${archivo}: completa y sin medición`, async ({ page }, info) => {
    const google = [];
    page.on('request', (r) => { if (/googletagmanager|google-analytics/.test(r.url())) google.push(r.url()); });
    await page.goto(`/${archivo}.html`);
    await expect(page.locator('h1')).toHaveText(titulo);
    const texto = await page.locator('main').innerText();
    expect(texto).not.toMatch(/\[|\{|RETENCION/); // sin huecos por rellenar
    if (archivo !== 'cookies') expect(texto).toContain('Titular:');
    expect(await page.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth)).toBe(true);
    for (const h of await page.locator('a[href$=".html"]').evaluateAll((as) => as.map((a) => a.href))) {
      expect((await page.request.get(h)).status(), h).toBe(200);
    }
    expect(google).toEqual([]);
    const carpeta = path.join('capturas', info.project.name);
    fs.mkdirSync(carpeta, { recursive: true });
    await page.screenshot({ path: path.join(carpeta, `legal-${archivo}.png`), fullPage: true });
  });
}

test('se llega desde el banner y el pie, y la política abre las preferencias', async ({ page }) => {
  await page.goto('/');
  await page.locator('#cookies a').click();
  await expect(page.locator('h1')).toHaveText('Política de cookies');
  await page.goto('/');
  await page.locator('[data-ck="rechazar"]').click();
  for (const a of ['aviso-legal.html', 'privacidad.html']) await expect(page.locator(`footer a[href="${a}"]`)).toBeVisible();
  await page.goto('/cookies.html');
  await page.locator('a.boton').click();
  await expect(page.locator('#ck-ajustes')).toBeVisible();
});
