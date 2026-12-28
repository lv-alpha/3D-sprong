# Opnieuw bouwen

## Nodig

- Node 22 of nieuwer, Python 3.12 of nieuwer en Google Chrome
- `gcc` met OpenMP, alleen voor het licht
- Linux. Op Windows werkt WSL waarschijnlijk ook, maar dat is niet getest

```bash
npm ci
pip install -r gereedschap/requirements.txt
```

Staat Chrome ergens anders dan `/usr/bin/google-chrome`? Geef dan de plek mee: `CHROME=/pad/naar/chrome gereedschap/bouw.sh route`.

## Bouwen

```bash
gereedschap/bouw.sh pagina   # alleen samenvoegen, enkele seconden
gereedschap/bouw.sh route    # ook de demoroute, ongeveer een minuut
gereedschap/bouw.sh licht    # ook licht en model, ongeveer 10 minuten
gereedschap/bouw.sh gebouw   # na een wijziging aan het gebouw zelf
```

Voor een snelle proef met meer ruis: `STRALEN=8 gereedschap/bouw.sh licht`.

De route stopt met een melding als er geen pad is of als het pad door een raam zou gaan. `controle.py` loopt daarna de hele demo na op botsingen en draaisnelheid.

## Bekijken tijdens het werk

De pagina in `bron/` haalt losse bestanden op en werkt daarom niet met dubbelklikken. Start een kleine webserver:

```bash
python3 -m http.server -d bron 8000
```

Open daarna http://localhost:8000. Hiervoor is internet nodig, omdat three.js dan van jsDelivr komt. Het eindproduct in de hoofdmap heeft geen internet nodig.

## Het gebouw zelf wijzigen

Dit is de enige stap die niet volledig met deze repository kan.

1. Pas `gereedschap/gebouw.py` aan en draai het. Dat schrijft de bestanden in `onderdelen/`, in de taal Partdown.
2. Claude 3D Builds rekent die om naar driehoeken. Die rekenkern hoort bij Claude en staat hier niet. Bouw met `daken_erop` op 1 en bewaar het resultaat als `gereedschap/gebouw.json.gz`.
3. Draai `gereedschap/bouw.sh gebouw`.

Zonder Claude kun je `gebouw.json.gz` ook uit een ander 3D-programma maken, zolang de opbouw van het bestand gelijk blijft: per onderdeel een naam, een kleur, punten, driehoeken en vlakken.
