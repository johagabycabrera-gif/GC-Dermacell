// Toma una captura de página completa de una URL.
// Uso:
//   node screenshot.mjs http://localhost:3000
//   node screenshot.mjs http://localhost:3000 portada          (etiqueta en el nombre)
//   node screenshot.mjs http://localhost:3000 portada --movil  (vista de celular)
// Guarda en ./capturas-temporales/captura-N[-etiqueta].png (N se autoincrementa)

import puppeteer from "puppeteer-core";
import fs from "node:fs";
import path from "node:path";

const args = process.argv.slice(2);
const url = args.find((a) => !a.startsWith("--")) || "http://localhost:3000";
const etiqueta = args.filter((a) => !a.startsWith("--"))[1] || "";
const movil = args.includes("--movil");

const CHROME =
  process.env.CHROME_PATH ||
  "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";

const carpeta = path.resolve("capturas-temporales");
fs.mkdirSync(carpeta, { recursive: true });

const numeros = fs
  .readdirSync(carpeta)
  .map((f) => f.match(/^captura-(\d+)/))
  .filter(Boolean)
  .map((m) => Number(m[1]));
const n = (numeros.length ? Math.max(...numeros) : 0) + 1;
const nombre = `captura-${n}${etiqueta ? "-" + etiqueta : ""}${movil ? "-movil" : ""}.png`;
const destino = path.join(carpeta, nombre);

const navegador = await puppeteer.launch({ executablePath: CHROME, headless: true });
try {
  const pagina = await navegador.newPage();
  await pagina.setViewport(
    movil
      ? { width: 390, height: 844, deviceScaleFactor: 2, isMobile: true }
      : { width: 1440, height: 900 }
  );
  await pagina.goto(url, { waitUntil: "networkidle0", timeout: 30000 });
  // Pequeña espera para animaciones y fuentes
  await new Promise((r) => setTimeout(r, 500));
  await pagina.screenshot({ path: destino, fullPage: true });
  console.log(`Captura guardada: ${path.relative(process.cwd(), destino)}`);
} finally {
  await navegador.close();
}
