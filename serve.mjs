// Servidor local sin dependencias: node serve.mjs  →  http://localhost:3000
import http from "node:http";
import fs from "node:fs";
import path from "node:path";

const PUERTO = Number(process.env.PORT) || 3000;
const RAIZ = path.resolve(".");
const TIPOS = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "text/javascript; charset=utf-8",
  ".mjs": "text/javascript; charset=utf-8",
  ".json": "application/json",
  ".png": "image/png",
  ".jpg": "image/jpeg",
  ".jpeg": "image/jpeg",
  ".gif": "image/gif",
  ".svg": "image/svg+xml",
  ".webp": "image/webp",
  ".ico": "image/x-icon",
  ".woff2": "font/woff2",
  ".mp4": "video/mp4",
};

http
  .createServer((req, res) => {
    let ruta = decodeURIComponent(req.url.split("?")[0]);
    if (ruta.endsWith("/")) ruta += "index.html";
    const archivo = path.join(RAIZ, ruta);
    if (!archivo.startsWith(RAIZ)) {
      res.writeHead(403).end("Prohibido");
      return;
    }
    fs.readFile(archivo, (err, datos) => {
      if (err) {
        res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" }).end("No encontrado");
        return;
      }
      const tipo = TIPOS[path.extname(archivo).toLowerCase()] || "application/octet-stream";
      // Los videos se piden por trozos (Range); Safari no los reproduce sin esto.
      const rango = req.headers.range && req.headers.range.match(/bytes=(\d*)-(\d*)/);
      if (rango) {
        const total = datos.length;
        const inicio = rango[1] ? Number(rango[1]) : Math.max(0, total - Number(rango[2]));
        // Si piden "hasta el final", se envía en trozos de 512 KB para que cada petición termine
        const TROZO = 512 * 1024;
        const fin = rango[1] && rango[2]
          ? Math.min(Number(rango[2]), total - 1)
          : rango[1] ? Math.min(inicio + TROZO - 1, total - 1) : total - 1;
        res.writeHead(206, {
          "Content-Type": tipo,
          "Content-Range": `bytes ${inicio}-${fin}/${total}`,
          "Accept-Ranges": "bytes",
          "Content-Length": fin - inicio + 1,
          "Cache-Control": "no-store",
        });
        res.end(datos.subarray(inicio, fin + 1));
        return;
      }
      res.writeHead(200, { "Content-Type": tipo, "Accept-Ranges": "bytes", "Cache-Control": "no-store" }).end(datos);
    });
  })
  .listen(PUERTO, () => console.log(`Servidor en http://localhost:${PUERTO}`));
