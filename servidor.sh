#!/bin/sh
# Abre la página en http://localhost:8000 (Ctrl+C para detener)
cd "$(dirname "$0")"
echo "Servidor en http://localhost:8000"
python3 -m http.server 8000
