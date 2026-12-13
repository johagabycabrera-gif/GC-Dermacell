# Efecto de video de portada (LUM)

Lo único que nos interesa de lum.com.ec: **la portada con video de fondo**.
Captura: [03-video-portada.jpg](03-video-portada.jpg)

## Qué lo hace verse así
1. **Video a pantalla completa**: la portada mide exactamente el alto de la pantalla (100vh).
2. **El video cubre todo sin deformarse** (`object-fit: cover`) y está centrado.
3. **Se reproduce solo, sin sonido y en bucle** (`autoplay muted loop playsinline`).
   Sin `muted` y `playsinline`, los celulares no lo reproducen automáticamente.
4. **Capa oscura encima**: negro al **30 %** de opacidad. Hace que el texto se lea
   sin tapar el video.
5. **Imágenes en primer plano, suaves y lentas** (manos, piedras calientes, piel):
   transmite calma. El video es lo que da el ambiente, no el código.
6. **Texto abajo del centro**, una sola frase, letra con serifa muy fina
   (peso 100, 38px), color **durazno/arena `#E4BDA0`**, y una flecha ↓ del mismo color.

Su video: `lumvideohome30.mp4` (no lo usamos: es de ellos. Gabriela necesitará un video propio).

## Código limpio, listo para usar

```html
<section class="portada">
  <video class="portada__video" autoplay muted loop playsinline poster="assets/img/portada.jpg">
    <source src="assets/video/portada.mp4" type="video/mp4" />
  </video>
  <div class="portada__capa"></div>
  <div class="portada__contenido">
    <h1>Frase principal de la portada</h1>
    <a href="#servicios" class="portada__flecha" aria-label="Ver más">↓</a>
  </div>
</section>
```

```css
.portada {
  position: relative;
  height: 100vh;
  height: 100svh;            /* alto correcto en celulares */
  overflow: hidden;
  display: flex;
  align-items: flex-end;     /* texto en la parte baja, como LUM */
  justify-content: center;
  padding-bottom: 18vh;
  text-align: center;
}

.portada__video {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  object-fit: cover;         /* llena sin deformar */
}

.portada__capa {
  position: absolute;
  inset: 0;
  background: rgb(0 0 0 / 0.3);   /* oscurecido al 30 % */
}

.portada__contenido {
  position: relative;        /* queda por encima del video y la capa */
  color: #E4BDA0;            /* LUM; para Gabriela probar dorado/crema */
}

.portada__contenido h1 {
  font-family: "Cormorant Garamond", Georgia, serif;  /* serifa fina */
  font-weight: 300;
  font-size: clamp(1.8rem, 4vw, 2.6rem);
  line-height: 1.1;
  margin-bottom: 1rem;
}

.portada__flecha {
  font-size: 1.5rem;
  color: inherit;
  animation: flotar 2s ease-in-out infinite;
}

@keyframes flotar {
  50% { transform: translateY(6px); }
}

/* Si la persona pidió menos movimiento, se muestra la imagen fija */
@media (prefers-reduced-motion: reduce) {
  .portada__video { display: none; }
  .portada { background: url("../assets/img/portada.jpg") center / cover; }
  .portada__flecha { animation: none; }
}
```

## Notas para la página de Gabriela
- **El video**: corto (10–20 s), sin cortes bruscos, en bucle, MP4, idealmente menos de 5 MB.
  Ideas: manos aplicando un tratamiento facial, texturas de cremas, luz suave sobre la piel.
- **`poster`**: una foto que se ve mientras carga el video (evita la portada "vacía" que tiene LUM).
- La letra de LUM ("New York") es de Apple y no se puede usar en web; "Cormorant Garamond"
  (Google Fonts, gratis) da un efecto parecido y combina con el logo.
- La flecha que "flota" es un añadido nuestro; en LUM está quieta.

## Descartado del código pegado
Todo lo demás era de plantilla (WordPress, WooCommerce, Bootstrap, Swiper) y no aporta nada.
De lo general de LUM solo vale como referencia: fondo `#D9D3BB`, verde `#033E3C`,
durazno `#E4BDA0` y la letra "Manrope" para textos.
