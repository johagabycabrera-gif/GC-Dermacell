"""Portada para celular: video vertical solo con espacios (sin personas), de lo macro a lo micro.

Uso (desde la raíz del proyecto):
    python3 herramientas/montaje_vertical_espacios.py

Usa las mismas funciones que montaje_video.py, con otras tomas y fundidos más suaves.
Genera:
    videos-finales/portada-espacios-vertical-1080.mp4  → alta calidad (1080x1920)
    assets/video-web/portada-espacios.mp4              → versión para la web (720x1280)
"""

import shutil

import montaje_video as m

m.TEMP = m.RAIZ / "videos-finales" / "_espacios"
m.SALIDA_HQ = m.RAIZ / "videos-finales" / "portada-espacios-vertical-1080.mp4"
SALIDA_WEB = m.RAIZ / "assets" / "video-web" / "portada-espacios.mp4"
m.FUNDIDO = 1.0  # fundidos suaves, como en el tríptico
FUNDIDO_BUCLE = 0.6

# Mismos espacios que el tríptico, uno detrás de otro (archivo, inicio, duración en el original)
TOMAS = [
    ("C0605", 0.5, 3.6),   # entrada por el arco
    ("C0605", 9.6, 3.6),   # sala con la silueta
    ("C0606", 0.3, 3.6),   # recepción
    ("C0587", 10.0, 3.2),  # pared del logo
    ("C0590", 7.0, 3.4),   # certificados
    ("C0597", 0.3, 3.6),   # cabina del espejo redondo
    ("C0596", 0.5, 3.6),   # cabina con lámpara
    ("C0594", 2.5, 3.6),   # equipo corporal
    ("C0595", 4.6, 3.6),   # sala del láser
    ("C0598", 2.0, 3.6),   # hidrofacial
    ("C0602", 1.5, 3.6),   # estanterías
    ("C0603", 1.0, 3.6),   # vitrina
    ("C0594", 10.0, 3.6),  # detalle corporal
    ("C0598", 6.1, 3.6),   # detalle hidrofacial
    ("C0599", 3.6, 3.8),   # pantalla del analizador de piel
]


def main():
    m.TEMP.mkdir(parents=True, exist_ok=True)
    print(f"Preparando {len(TOMAS)} tomas…", flush=True)
    tomas = [m.preparar_toma(i, *t) for i, t in enumerate(TOMAS)]
    print("Uniendo con fundidos…", flush=True)
    total = m.unir(tomas)
    shutil.rmtree(m.TEMP)
    print("Versión para la web…", flush=True)
    m.correr([
        m.FFMPEG, "-v", "error", "-y", "-i", m.SALIDA_HQ, "-an",
        "-vf", f"scale=720:1280,fade=t=out:st={total - FUNDIDO_BUCLE:.3f}:d={FUNDIDO_BUCLE}:color=0x3A2C22,format=yuv420p",
        "-c:v", "libx264", "-preset", "slow", "-crf", "28", "-profile:v", "high",
        "-movflags", "+faststart", SALIDA_WEB,
    ])
    for f in (m.SALIDA_HQ, SALIDA_WEB):
        print(f"{f.relative_to(m.RAIZ)}: {f.stat().st_size / 1e6:.1f} MB")
    print(f"Duración: {total:.1f} s")


if __name__ == "__main__":
    main()
