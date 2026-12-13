// Número de WhatsApp de Gabriela: código de país (593) + número sin el 0 inicial.
const WHATSAPP = "593987789834";

// Enlaces de WhatsApp con mensaje listo según el tratamiento
const crearEnlace = (servicio) => {
  const texto = servicio
    ? `¡Hola, Gaby! Quiero agendar una valoración para ${servicio}.`
    : "¡Hola, Gaby! Quiero agendar una valoración.";
  return `https://wa.me/${WHATSAPP}?text=${encodeURIComponent(texto)}`;
};

document.querySelectorAll("[data-servicio]").forEach((enlace) => {
  enlace.href = crearEnlace(enlace.dataset.servicio);
  enlace.target = "_blank";
  enlace.rel = "noopener";
});

// Portada: tríptico HD en pantallas horizontales (computadora) y video vertical en celulares
const videoPortada = document.querySelector(".portada__video");
const esHorizontal = window.matchMedia("(min-width: 761px) and (min-aspect-ratio: 1/1)");

const elegirVideoPortada = () => {
  if (!videoPortada) return;
  const tipo = esHorizontal.matches ? "horizontal" : "vertical";
  const src = videoPortada.dataset[tipo];
  if (videoPortada.getAttribute("src") === src) return;
  videoPortada.poster = videoPortada.dataset[`${tipo}Poster`];
  videoPortada.src = src;
  videoPortada.play().catch(() => {});
};

elegirVideoPortada();
esHorizontal.addEventListener("change", elegirVideoPortada);

// Año actual en el pie de página
document.getElementById("anio").textContent = new Date().getFullYear();

// Menú del celular
const menuBtn = document.querySelector(".barra__menu");
const nav = document.querySelector(".barra__nav");

menuBtn.addEventListener("click", () => {
  const abierto = nav.classList.toggle("abierto");
  menuBtn.setAttribute("aria-expanded", abierto);
  menuBtn.setAttribute("aria-label", abierto ? "Cerrar menú" : "Abrir menú");
});

nav.querySelectorAll("a").forEach((enlace) =>
  enlace.addEventListener("click", () => {
    nav.classList.remove("abierto");
    menuBtn.setAttribute("aria-expanded", "false");
  })
);

// El video de "Mi espacio" solo se carga y reproduce cuando se ve en pantalla
const videoEspacio = document.querySelector(".espacio__video");
const sinMovimiento = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

if (videoEspacio && !sinMovimiento && "IntersectionObserver" in window) {
  new IntersectionObserver(([entrada]) => {
    if (entrada.isIntersecting) videoEspacio.play().catch(() => {});
    else videoEspacio.pause();
  }, { threshold: 0.3 }).observe(videoEspacio);
}

// Los videos de Instagram se cargan solo cuando la sección está cerca (la página abre más rápido)
const seccionInsta = document.getElementById("instagram");

if (seccionInsta && "IntersectionObserver" in window) {
  const observador = new IntersectionObserver(([entrada]) => {
    if (!entrada.isIntersecting) return;
    observador.disconnect();
    const script = document.createElement("script");
    script.src = "https://www.instagram.com/embed.js";
    script.async = true;
    document.body.appendChild(script);
  }, { rootMargin: "600px" });
  observador.observe(seccionInsta);
}
