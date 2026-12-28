# Plan: de code opsplitsen in modules

Verkend op 28 december 2026. Status: stap 1 is gedaan, stap 2 en 3 zijn nog niet besloten.

## Aanleiding

De scène, het licht, de besturing, de menu's en de demo staan samen in één script. Dat is compact, maar lastig te lezen en te wijzigen. Het voorstel is een indeling in losse bestanden per taak.

## Wat al gescheiden is

- Muren, vloeren en meubels: `model.json`
- De demoroute: `route.json`
- Het licht: vier lichtkaarten

Woningen en bouwnummers komen niet voor. In dit project gaat het om ruimtes.

## Voorgestelde indeling

```
src/
  main.js            start en tekenlus
  toestand.js        positie, schakelaars, demo
  scene/             gebouw, licht, materialen, omgeving
  figuren/           mensen, orkest, tafeltennis
  besturing/         lopen, botsingen, deuren
  interface/         knopjes, kaart, demobalk
data/
  ruimtes.json       naam, oppervlakte, uitleg, plek
public/              model, route, lichtkaarten
gereedschap/         scripts voor gebouw, licht en route
```

## Stappen

1. **Gedaan:** bron en scripts veiligstellen in deze repository.
2. **Open:** ruimtegegevens naar `data/ruimtes.json`. Nu staan ze op drie plekken: `RUIMTES` en `PLEK` in `bron/index.html` en de stops in `route.py`.
3. **Open:** de code opsplitsen, met een hulpmiddel zoals Vite dat er weer één bestand van maakt.

## Afwegingen

- **Voor:** sneller iets terugvinden, veiliger wijzigen, beter samenwerken.
- **Tegen:** een extra bouwstap, en bezoekers zien geen verschil.
- **Lastigste deel:** veel onderdelen gebruiken dezelfde gegevens, zoals de positie en de schakelaars. Die gaan eerst naar `toestand.js`.
- **Aanpak:** na elke stap de beelden en de route vergelijken met de versie ervoor.

Stap 2 en 3 lonen vooral bij flink doorbouwen, bij samenwerken of als de opzet ook voor andere gebouwen gebruikt gaat worden.
