#!/usr/bin/env bash
# Maakt de wandeling opnieuw. Gebruik: ./bouw.sh [alles|licht|route|pagina|gebouw]
#   pagina  alleen index.html samenvoegen (na een wijziging in bron/index.html)
#   route   demoroute berekenen en samenvoegen (na route.py)
#   licht   licht, model, route en pagina (na inrichting.py of lampen.py), ongeveer 10 minuten
#   gebouw  als licht, maar eerst verborgen vlakken zoeken (na een nieuw gebouw.json.gz)
set -euo pipefail
cd "$(dirname "$0")"; wat=${1:-pagina}; [ "$wat" = alles ] && wat=licht; stralen=${STRALEN:-96}
case "$wat" in pagina|route|licht|gebouw) ;; *) sed -n 2,6p "$0"; exit 1;; esac
mkdir -p werk; [ -d ../node_modules/three ] || (cd .. && npm ci)
(cd .. && npx esbuild gereedschap/drie.js --bundle --minify --format=iife --global-name=THREE --outfile=gereedschap/werk/drie.min.js --log-level=error)
if [ "$wat" = licht ] || [ "$wat" = gebouw ]; then
  gcc -O3 -march=native -ffast-math -fopenmp licht.c -o werk/licht -lm 2>/dev/null
  if [ "$wat" = gebouw ]; then python3 verborgen.py; fi
  python3 licht_voorbereiden.py; werk/licht "$stralen" 0; werk/licht "$stralen" 1; python3 licht_inpakken.py licht
fi
if [ "$wat" != pagina ]; then python3 route.py; python3 controle.py; fi
python3 samenvoegen.py
