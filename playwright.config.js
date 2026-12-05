// Pruebas de pantalla de la web de Kora.
// Referencia de móvil: iPhone 13 con Safari (motor WebKit), viewport útil 390x664 CSS px
// con las barras de Safari visibles. Es el escenario peor: la pantalla más pequeña de las
// habituales y de las más usadas. Si funciona en la pequeña, funciona en las grandes. Ver README, sección
// «Pantalla de referencia».
const { defineConfig, devices } = require('@playwright/test');

module.exports = defineConfig({
  testDir: './tests',
  outputDir: './test-results',
  reporter: [['list']],
  use: {
    baseURL: 'http://127.0.0.1:4173',
  },
  webServer: {
    command: 'python3 -m http.server 4173 --bind 127.0.0.1',
    url: 'http://127.0.0.1:4173',
    reuseExistingServer: true,
  },
  projects: [
    {
      // Referencia principal. Todo componente se decide primero aquí.
      name: 'iphone-13-safari',
      use: { ...devices['iPhone 13'] },
    },
    {
      // Comprobación secundaria de escritorio, también con Safari.
      name: 'safari-escritorio',
      use: { ...devices['Desktop Safari'], viewport: { width: 1440, height: 900 } },
    },
  ],
});
