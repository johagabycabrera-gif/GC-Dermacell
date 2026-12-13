# Agente Redes y Web

Página web hecha con HTML, CSS y JavaScript. No hace falta instalar nada.

## Estructura

```
├── index.html        → contenido de la página
├── css/styles.css    → estilos (colores y fuentes en :root, arriba del archivo)
├── js/main.js        → interactividad (menú móvil, formulario)
├── assets/img/       → imágenes
├── assets/icons/     → iconos y favicon
├── servidor.sh       → servidor local
└── .vscode/          → configuración del editor
```

## Ver la página

**Opción 1 (recomendada):** instala la extensión **Live Server** en VS Code (te la sugerirá al abrir la carpeta), abre `index.html` y pulsa **Go Live** abajo a la derecha. La página se recarga sola al guardar.

**Opción 2:** en la terminal, dentro de esta carpeta:

```sh
./servidor.sh
```

Luego abre http://localhost:8000 (Ctrl+C para detenerlo).

## Siguientes pasos

- Cambia textos en `index.html` y colores en `css/styles.css`.
- Pon tus imágenes en `assets/img/` y úsalas con `<img src="assets/img/foto.jpg" alt="...">`.
- Para que el formulario envíe correos de verdad, conéctalo a un servicio como Formspree.
