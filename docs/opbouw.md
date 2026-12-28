# Opbouw

Waar staat wat, en wat pas je waar aan? Bijgewerkt op 28 december 2026.

## Van tekening naar pagina

```
gebouw.py ──> onderdelen/ ──> gebouw.json.gz ─┐
              (Claude 3D Builds)              ├─> licht ──> model.json + 4 lichtkaarten ─┐
inrichting.py + lampen.py ────────────────────┘                                          ├─> index.html
                                      route.py ──> route.json ───────────────────────────┤
                                      bron/index.html (code, vormgeving, figuren) ───────┘
```

De `index.html` in de hoofdmap is het **eindproduct**. Pas die niet met de hand aan: hij wordt bij elke bouw overschreven.

## Mappen

| Plek | Inhoud |
|---|---|
| `index.html` | Eindproduct: alles in één bestand. Dit toont GitHub Pages |
| `bron/index.html` | De broncode van de pagina |
| `bron/model.json` | Gebouw en inrichting als driehoeken, plus deuren en lampen |
| `bron/route.json` | Het berekende pad van de demowandeling |
| `bron/vol_*.webp`, `leeg_*.webp` | Lichtkaarten: dag en lampen, met en zonder inrichting |
| `gereedschap/` | Scripts die het bovenstaande maken |
| `docs/` | Deze documentatie |

## Wat pas je waar aan?

| Wens | Bestand | Daarna |
|---|---|---|
| Kleuren, knoppen, teksten op het startscherm | `bron/index.html` | `bouw.sh pagina` |
| Materialen, mensen, orkest, omgeving, avondstand | `bron/index.html` | `bouw.sh pagina`, en `route` als er iets in de weg kan staan |
| Uitleg, volgorde en kijkrichting van de demo | `gereedschap/route.py` | `bouw.sh route` |
| Meubels en voorraad | `gereedschap/inrichting.py` | `bouw.sh licht` |
| Lampen | `gereedschap/lampen.py` | `bouw.sh licht` |
| Muren, ramen, deuren, daken | `gereedschap/gebouw.py` | Eerst een nieuw `gebouw.json.gz`, dan `bouw.sh gebouw` |

Hoe dat werkt staat in [opnieuw-bouwen.md](opnieuw-bouwen.md).

## Wegwijzer in `bron/index.html`

De code is nu nog één script. Zoek op deze namen:

| Zoek op | Onderdeel |
|---|---|
| `RUIMTES` | Rechthoeken waarmee de naam van de ruimte wordt bepaald |
| `PLEK` | De lijst onder de knop Ruimtes |
| `GLAS`, `SCHUIF` | Ramen en schuifpuien |
| `Getekende materialen` | Baksteen, hout, vloeren en andere texturen |
| `Gedeelde stand van het licht` | Mengen van dag- en lamplicht |
| `Botsingen` | Waar je wel en niet kunt lopen |
| `Figuren, orkest en omgeving` | Mensen, instrumenten, bomen, weg, vaart en auto's |
| `Schakelaars` | Inrichting, mensen, orkest en avond |
| `Plattegrond` | Het kaartje |
| `Vier knopjes` | Kaart, opties, ruimtes en demo |
| `Demowandeling` | De automatische wandeling |

## Maten

Het model rekent in millimeters: x naar het oosten, y naar het noorden, z omhoog, met het nulpunt bij de zuidwesthoek van de muziekruimte. De 3D-scène rekent in meters en gebruikt x, hoogte, -y.
