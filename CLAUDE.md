# Reglas del proyecto: web de Gabriela Cabrera

Página web de Gabriela Cabrera, Tecnóloga en Estética y Dermatocosmiatra.
HTML + CSS + JavaScript puros (sin frameworks). Todo el contenido en español.

## Antes de escribir código de frontend
- Usa siempre la skill `frontend-design` antes de crear o rediseñar cualquier parte visual.
- Revisa `referencias/README.md` y las capturas de `referencias/` para mantener el estilo acordado.
- Usa los recursos de marca de `assets/img/` (logo: `logo con luz.PNG`, `logo fondo negro.PNG`). Nunca inventes un logo.
- Paleta de marca: crema/arena de fondo, dorado para acentos y letras elegantes con serifa (como el logo).

## Servidor local
- Sirve siempre la página en local con `node serve.mjs` (http://localhost:3000), en segundo plano.
- Nunca hagas capturas de un `file:///`; usa siempre `http://localhost:3000`.
- Si el servidor ya está corriendo, no abras otro.

## Workflow de capturas (obligatorio)
- Puppeteer: se usa `puppeteer-core` (instalado en `node_modules/` con `npm install`) con el
  Google Chrome del Mac: `/Applications/Google Chrome.app`. No se descarga otro Chrome.
- `screenshot.mjs` está en la raíz del proyecto. Úsalo tal cual, sin modificarlo.
- Node.js está en `~/.local/node/bin` (añadido al PATH en `~/.zshrc`). Si `node` no se encuentra,
  antepón `export PATH="$HOME/.local/node/bin:$PATH";` al comando.

1. Tras cada cambio visual, toma una captura. **Siempre desde localhost:**
   - Escritorio: `node screenshot.mjs http://localhost:3000`
   - Con etiqueta: `node screenshot.mjs http://localhost:3000 <etiqueta>` → `captura-N-<etiqueta>.png`
   - Celular:   `node screenshot.mjs http://localhost:3000 <etiqueta> --movil`
2. Las capturas se guardan automáticamente en `capturas-temporales/captura-N.png`
   (N se autoincrementa; nunca se sobrescriben).
3. Abre el PNG de `capturas-temporales/` con la herramienta Read: Claude puede ver y analizar la imagen directamente.
4. Si hay una imagen de referencia, compárala con la captura punto por punto y **sé específico**:
   "el título mide 32px pero la referencia muestra ~24px", "la separación entre tarjetas es 16px pero debería ser 24px".
5. Revisa: espaciado/padding, tamaño/peso/interlineado de letra, colores (hex exacto),
   alineación, border-radius, sombras y tamaño de imágenes.
6. Corrige cada diferencia, vuelve a capturar y compara otra vez.
7. Haz **al menos 2 rondas** de comparación. Termina solo cuando no queden diferencias visibles
   o cuando la usuaria diga que está bien.
8. Revisa siempre también la versión de celular.

## Si hay una imagen de referencia
- Igualar exactamente la composición, los espacios, la tipografía y los colores. No "mejorar" el diseño por tu cuenta.
- Si algo no se puede igualar (fuente de pago, foto que no tenemos), usa la alternativa más cercana y dilo.

## Calidad
- Diseño adaptado a celular primero; la mayoría de clientas entrarán desde el móvil.
- Botón de WhatsApp flotante y botón visible de "Agenda tu cita".
- Textos cortos, sin errores de ortografía.
- Imágenes con `alt` descriptivo y optimizadas (peso razonable).
- No dejes información desactualizada (fechas, promociones vencidas).

## Estructura
- `index.html` → contenido
- `css/styles.css` → estilos (variables de color y letra en `:root`)
- `js/main.js` → interactividad
- `assets/img/` → logo y fotos
- `referencias/` → páginas de inspiración y notas
- `capturas-temporales/` → capturas del workflow (no se suben a git)
