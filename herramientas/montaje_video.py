"""Montaje "de lo macro a lo micro" con todos los videos del consultorio.

Uso (desde la raíz del proyecto):
    python3 herramientas/montaje_video.py

Genera:
    videos-finales/gaby-macro-a-micro-1080.mp4   → calidad alta, para redes (vertical 1080x1920)
    assets/video-web/recorrido.mp4               → versión liviana para la web (720x1280)

Para cambiar el orden o los tramos, edita la lista TOMAS: (archivo, segundo de inicio, duración en el original).
"""

import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / "assets" / "videos"
TEMP = RAIZ / "videos-finales" / "_tomas"
SALIDA_HQ = RAIZ / "videos-finales" / "gaby-macro-a-micro-1080.mp4"
SALIDA_WEB = RAIZ / "assets" / "video-web" / "recorrido.mp4"
LOGO = RAIZ / "assets" / "img" / "web" / "logo-dorado.png"

FFMPEG = shutil.which("ffmpeg") or str(Path.home() / ".local" / "bin" / "ffmpeg")

VELOCIDAD = 0.8  # 0.8 = 20 % más lento, se ve más suave
FUNDIDO = 0.4  # segundos de fundido entre tomas
FPS = 30
CIERRE = 3.0  # segundos del cierre con el logo

# (archivo, inicio, duración) — de lo general al detalle
TOMAS = [
    # 1. El lugar
    ("C0605", 0.5, 4.0),  # entrada por el arco y pasillo
    ("C0605", 9.6, 3.0),  # silueta dibujada en la pared
    ("C0607", 0.5, 3.0),  # recepción
    ("C0606", 6.6, 3.0),  # pared iluminada con el logo
    ("C0587", 13.6, 3.0),  # certificados
    # 2. Gaby
    ("C0588", 17.0, 3.2),  # con la laptop frente al logo
    ("C0587", 6.6, 2.6),  # riendo
    ("C0590", 15.0, 3.0),  # con su café en la recepción
    ("C0592", 7.5, 3.0),
    ("C0589", 3.4, 2.6),
    ("C0591", 8.7, 2.4),
    ("C0593", 7.6, 2.6),  # risa con la fotógrafa
    # 3. La cabina
    ("C0596", 0.5, 2.8),
    ("C0597", 0.3, 3.2),
    # 4. Los equipos
    ("C0594", 2.5, 3.0),  # corporal
    ("C0595", 4.6, 3.0),  # láser
    ("C0598", 3.0, 3.2),  # hidrofacial
    # 5. Los productos
    ("C0604", 0.4, 3.0),
    ("C0602", 1.5, 3.0),
    ("C0601", 0.6, 2.8),
    ("C0603", 1.0, 3.0),
    # 6. El detalle: análisis de piel
    ("C0600", 3.6, 3.6),
    ("C0599", 4.2, 3.4),
]


def correr(args):
    print("  ffmpeg", " ".join(str(a) for a in args[1:6]), "…")
    subprocess.run(args, check=True)


def preparar_toma(i, archivo, inicio, duracion):
    """Recorta, pone en vertical 1080x1920, ralentiza y quita el audio."""
    destino = TEMP / f"{i:02d}_{archivo}.mp4"
    filtro = (
        f"setpts=PTS/{VELOCIDAD},fps={FPS},"
        "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,setsar=1,format=yuv420p"
    )
    correr([
        FFMPEG, "-v", "error", "-y",
        "-ss", str(inicio), "-t", str(duracion), "-i", ORIGEN / f"{archivo}.MP4",
        "-an", "-vf", filtro,
        "-c:v", "libx264", "-preset", "medium", "-crf", "16",
        destino,
    ])
    return destino, duracion / VELOCIDAD


def preparar_cierre():
    """Fondo crema con el logo al centro."""
    destino = TEMP / "99_cierre.mp4"
    correr([
        FFMPEG, "-v", "error", "-y",
        "-f", "lavfi", "-i", f"color=c=0xFFF3E4:s=1080x1920:r={FPS}:d={CIERRE}",
        "-i", LOGO,
        "-filter_complex", "[1]scale=760:-1[l];[0][l]overlay=(W-w)/2:(H-h)/2,format=yuv420p,setsar=1",
        "-c:v", "libx264", "-crf", "16", destino,
    ])
    return destino, CIERRE


def unir(tomas):
    """Une todas las tomas con fundidos cruzados."""
    entradas, filtros = [], []
    for ruta, _ in tomas:
        entradas += ["-i", ruta]
    acumulado = tomas[0][1]
    anterior = "[0:v]"
    for i in range(1, len(tomas)):
        offset = acumulado - FUNDIDO
        etiqueta = f"[v{i}]"
        filtros.append(f"{anterior}[{i}:v]xfade=transition=fade:duration={FUNDIDO}:offset={offset:.3f}{etiqueta}")
        anterior = etiqueta
        acumulado = offset + tomas[i][1]
    filtros.append(f"{anterior}fade=t=in:st=0:d=0.6,format=yuv420p[final]")

    SALIDA_HQ.parent.mkdir(parents=True, exist_ok=True)
    correr([
        FFMPEG, "-v", "error", "-y", *entradas,
        "-filter_complex", ";".join(filtros), "-map", "[final]",
        "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-movflags", "+faststart",
        SALIDA_HQ,
    ])
    return acumulado


def version_web():
    correr([
        FFMPEG, "-v", "error", "-y", "-i", SALIDA_HQ,
        "-vf", "scale=720:1280", "-c:v", "libx264", "-preset", "slow", "-crf", "28",
        "-profile:v", "high", "-movflags", "+faststart", "-an",
        SALIDA_WEB,
    ])


def main():
    TEMP.mkdir(parents=True, exist_ok=True)
    print(f"Preparando {len(TOMAS)} tomas…")
    tomas = [preparar_toma(i, *t) for i, t in enumerate(TOMAS)]
    tomas.append(preparar_cierre())
    print("Uniendo con fundidos…")
    total = unir(tomas)
    print("Versión para la web…")
    version_web()
    shutil.rmtree(TEMP)
    for f in (SALIDA_HQ, SALIDA_WEB):
        print(f"{f.relative_to(RAIZ)}: {f.stat().st_size / 1e6:.1f} MB")
    print(f"Duración: {total:.1f} s")


if __name__ == "__main__":
    sys.exit(main())
