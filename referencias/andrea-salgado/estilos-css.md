# Estilos CSS de andreasalgado.com

Copiados de las herramientas de desarrollador de Chrome el 12/12/2026.
La página está hecha con **Wix**: los colores están numerados (`--color_0` … `--color_65`)
en formato `R, G, B` y luego se asignan a funciones (`--wst-color-...`).

## Paleta de marca (la que sí usa el diseño)

| Variable Wix | Función | RGB | Hex | Color |
|---|---|---|---|---|
| `--color_44` | Acento 4 (fondo crema) | 255, 243, 228 | `#FFF3E4` | crema |
| `--color_43` | Acento 3 | 241, 113, 171 | `#F171AB` | rosa |
| `--color_41` / `--color_18` | Acento 1 / color de acción | 194, 161, 68 | `#C2A144` | dorado |
| `--color_42` / `--color_17` | Acento 2 | 249, 208, 89 | `#F9D059` | amarillo dorado |
| `--color_16` | Personalizado 2 | 252, 237, 192 | `#FCEDC0` | amarillo pálido |
| `--color_19` | Personalizado 4 | 125, 104, 45 | `#7D682D` | dorado oscuro |
| `--color_20` | Personalizado 5 | 62, 52, 22 | `#3E3416` | café muy oscuro |
| `--color_11` | Fondo principal | 250, 250, 250 | `#FAFAFA` | casi blanco |
| `--color_12` | Fondo secundario | 232, 230, 230 | `#E8E6E6` | gris claro |
| `--color_15` | Texto principal | 0, 0, 0 | `#000000` | negro |
| `--color_14` | Texto secundario | 153, 153, 151 | `#999997` | gris |

Otros grupos de la paleta Wix (tonos generados automáticamente):
- Durazno/naranja: `#FEC6AB`, `#F59F76`, `#FB5605`, `#A73903`, `#541D02`
- Arena/café: `#E8CBB1`, `#D1AA87`, `#BA7436`, `#7C4D24`, `#3E2712`
- Azul: `#AAB8E2`, `#8494C5`, `#5569A8`, `#01238B`, `#001246`

## Detalles técnicos útiles
- Escalado fluido: `--scaling-factor` con `clamp()` y `--one-unit: 1cqw` (o `1vw`),
  para que los tamaños crezcan con el ancho de pantalla.
- Fuentes definidas en variables (`--font_2` … `--font_10`) para títulos y texto.
  No venían en lo copiado; habría que copiar las reglas de `--font_*` para ver qué letras usa.

## Lo que NO es de la página
- Las variables `--upsale-...` (morado `#4f46e5`, etc.) vienen de una **extensión del navegador**,
  no del diseño de Andrea Salgado. Ignorarlas.
- `body { margin: 8px }` es el estilo por defecto de Chrome ("user agent stylesheet").

## Relevante para Gabriela Cabrera
El **dorado `#C2A144`** y el **crema `#FFF3E4`** de esta paleta encajan muy bien
con el logo de Gabriela (beige + dorado). Candidatos para nuestra paleta.
