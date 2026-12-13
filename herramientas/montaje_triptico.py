"""Portada para computadora: tres videos verticales lado a lado (tríptico) en Full HD.

Uso (desde la raíz del proyecto):
    python3 herramientas/montaje_triptico.py

Cada "momento" muestra 3 tomas a la vez (izquierda, centro, derecha). Al pasar al
siguiente momento, las columnas cambian una tras otra de izquierda a derecha con
un fundido suave, como una ola que cruza la pantalla.

Genera:
    videos-finales/portada-triptico-1080p.mp4   → para revisar (alta calidad)
    assets/video-web/portada-triptico.mp4       → versión para la web (con --web)
"""

import shutil
import subprocess
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIGEN = RAIZ / "assets" / "videos"
TEMP = RAIZ / "videos-finales" / "_triptico"
SALIDA_HQ = RAIZ / "videos-finales" / "portada-triptico-1080p.mp4"
SALIDA_WEB = RAIZ / "assets" / "video-web" / "portada-triptico.mp4"

FFMPEG = shutil.which("ffmpeg") or str(Path.home() / ".local" / "bin" / "ffmpeg")

ANCHO, ALTO = 1920, 1080
COL = ANCHO // 3  # 640 px, las columnas van juntas
LINEA = 2  # línea fina entre columnas, casi imperceptible
COLOR_LINEA = "0x2A211A@0.55"  # café oscuro semitransparente
COLOR_FUNDIDO = "0x3A2C22"  # mismo café oscuro del fondo de la portada

FPS = 30
VELOCIDAD = 0.8  # 20 % más lento
MOMENTO = 4.2  # segundos que dura cada momento
TRANSICION = 1.2  # duración del fundido en cada columna
DESFASE = 0.3  # retraso entre columnas (izquierda → derecha)
FUNDIDO_BUCLE = 0.6  # fundido al inicio y al final para que el bucle sea suave

# Cada momento: (izquierda, centro, derecha) → (archivo, segundo de inicio)
# Solo espacios, sin personas, y nunca el mismo espacio en dos columnas a la vez.
MOMENTOS = [
    [("C0605", 0.5), ("C0606", 0.3), ("C0597", 0.3)],   # entrada | recepción | cabina del espejo
    [("C0605", 9.6), ("C0590", 7.0), ("C0596", 0.5)],   # sala silueta | certificados | cabina con lámpara
    [("C0587", 10.0), ("C0594", 2.5), ("C0602", 1.5)],  # pared del logo | equipo corporal | estanterías
    [("C0595", 4.6), ("C0598", 2.0), ("C0603", 1.0)],   # sala del láser | hidrofacial | vitrina
    [("C0594", 10.0), ("C0599", 3.6), ("C0598", 6.1)],  # detalle corporal | pantalla analizador | detalle hidrofacial
]

N = len(MOMENTOS)
TOTAL = N * MOMENTO + 2 * DESFASE + TRANSICION


def correr(args):
    subprocess.run([str(a) for a in args], check=True)


def duracion(archivo):
    salida = subprocess.run(
        [FFMPEG, "-i", str(ORIGEN / f"{archivo}.MP4")], capture_output=True, text=True
    ).stderr
    h, m, s = salida.split("Duration: ")[1].split(",")[0].split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)


def largo_toma(i, col):
    """Segundos (ya ralentizados) que debe durar la toma i de la columna col."""
    inicio = i * MOMENTO + col * DESFASE if i > 0 else 0
    fin = (i + 1) * MOMENTO + col * DESFASE + TRANSICION if i < N - 1 else TOTAL
    return fin - inicio


def preparar_toma(i, col, archivo, inicio):
    destino = TEMP / f"c{col}_{i}.mp4"
    salida = largo_toma(i, col) + 0.2
    fuente = salida * VELOCIDAD
    inicio = max(0.0, min(inicio, duracion(archivo) - fuente - 0.1))
    filtro = (
        f"setpts=PTS/{VELOCIDAD},fps={FPS},"
        f"scale={COL}:-2,crop={COL}:{ALTO},setsar=1,format=yuv420p"
    )
    correr([
        FFMPEG, "-v", "error", "-y", "-ss", inicio, "-t", fuente,
        "-i", ORIGEN / f"{archivo}.MP4", "-an", "-vf", filtro,
        "-c:v", "libx264", "-preset", "fast", "-crf", "14", destino,
    ])
    return destino


def columna(col):
    """Une las tomas de una columna con barridos de izquierda a derecha."""
    tomas = [preparar_toma(i, col, *MOMENTOS[i][col]) for i in range(N)]
    entradas, filtros, anterior = [], [], "[0:v]"
    for ruta in tomas:
        entradas += ["-i", ruta]
    for i in range(1, N):
        offset = i * MOMENTO + col * DESFASE
        filtros.append(
            f"{anterior}[{i}:v]xfade=transition=fade:duration={TRANSICION}:offset={offset:.3f}[x{i}]"
        )
        anterior = f"[x{i}]"
    filtros.append(f"{anterior}trim=0:{TOTAL:.3f},setpts=PTS-STARTPTS[c]")
    destino = TEMP / f"columna{col}.mp4"
    correr([
        FFMPEG, "-v", "error", "-y", *entradas, "-filter_complex", ";".join(filtros),
        "-map", "[c]", "-c:v", "libx264", "-preset", "fast", "-crf", "14", destino,
    ])
    return destino


def triptico(columnas):
    filtro = (
        "[0:v][1:v][2:v]hstack=inputs=3,"
        f"drawbox=x={COL - LINEA // 2}:y=0:w={LINEA}:h={ALTO}:color={COLOR_LINEA}:t=fill,"
        f"drawbox=x={2 * COL - LINEA // 2}:y=0:w={LINEA}:h={ALTO}:color={COLOR_LINEA}:t=fill,"
        f"fade=t=in:st=0:d={FUNDIDO_BUCLE}:color={COLOR_FUNDIDO},"
        f"fade=t=out:st={TOTAL - FUNDIDO_BUCLE:.3f}:d={FUNDIDO_BUCLE}:color={COLOR_FUNDIDO},format=yuv420p[v]"
    )
    correr([
        FFMPEG, "-v", "error", "-y", *sum((["-i", c] for c in columnas), []),
        "-filter_complex", filtro, "-map", "[v]", "-t", f"{TOTAL:.3f}",
        "-c:v", "libx264", "-preset", "slow", "-crf", "18", "-movflags", "+faststart", SALIDA_HQ,
    ])


def version_web():
    correr([
        FFMPEG, "-v", "error", "-y", "-i", SALIDA_HQ, "-an",
        "-c:v", "libx264", "-preset", "slow", "-crf", "26", "-profile:v", "high",
        "-movflags", "+faststart", SALIDA_WEB,
    ])


def main():
    TEMP.mkdir(parents=True, exist_ok=True)
    columnas = []
    for col in range(3):
        print(f"Columna {col + 1} de 3…", flush=True)
        columnas.append(columna(col))
    print("Uniendo las tres columnas…", flush=True)
    triptico(columnas)
    shutil.rmtree(TEMP)
    print(f"{SALIDA_HQ.relative_to(RAIZ)}: {SALIDA_HQ.stat().st_size / 1e6:.1f} MB, {TOTAL:.1f} s")
    if "--web" in sys.argv:
        version_web()
        print(f"{SALIDA_WEB.relative_to(RAIZ)}: {SALIDA_WEB.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
