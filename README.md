# 3D-sprong

*Een 3D-impressie van de verbouwplannen van De Driesprong in Franeker*

Loop op ooghoogte door het gebouw: de sportzaal, de muziekruimte, de kantine, de kleedruimtes en alle ruimtes daartussen. Je loopt zelf rond of start de demowandeling.

**[Start de wandeling](https://lv-alpha.github.io/3D-sprong/)**

## Openen

Open de wandeling online via de link hierboven. Liever zonder internet? Download `index.html` en dubbelklik erop. De wandeling opent dan in je browser. Er hoeft niets geïnstalleerd te worden.

Op een website zetten kan ook: upload `index.html` naar een map op je server. Een gewone webserver is genoeg.

## Bediening

| | Computer | Telefoon of tablet |
|---|---|---|
| Lopen | Pijltjes of W A S D | Knop linksonder |
| Kijken | Muis | Vegen over het beeld |
| Sneller lopen | Shift | |
| Kaart, opties of ruimtes tonen | Toetsen K, O en R | Knopjes rechtsboven |
| Schakelaars | Toetsen 1 tot en met 4 | Onder **Opties** |
| Muis losmaken | Esc | |

- Deuren en schuifpuien gaan vanzelf open.
- Rechtsboven staan vier knopjes: **Kaart**, **Opties**, **Ruimtes** en **Demo**. Daarmee klap je alles in en uit, zodat je op een klein scherm meer van het gebouw ziet.
- Klik op de plattegrond of kies een plek onder **Ruimtes** om direct ergens heen te gaan.
- De **demowandeling** loopt in ruim 6 minuten langs alle ruimtes, met uitleg. De route begint en eindigt bij de hoofdingang.

## Schakelaars

Je vindt ze onder **Opties**.

1. **Inrichting:** losse tafels, stoelen, tafeltennistafels, banken, stellingen en planten
2. **Mensen:** bezoekers en drie partijen tafeltennis
3. **Orkest:** een harmonieorkest van 60 muzikanten met dirigent
4. **Avond:** het gebouw met de lampen aan

## Wat je ziet

Het model is nagebouwd op basis van de tekeningen van het voorlopig ontwerp. Niet alles staat op die tekeningen:

- **Geschat:** onder meer de hoogte van de ramen aan de westzijde, de grenzen van het terrein en de hoogte van de klimaatunits.
- **Omgeving:** de weg, de vaart, de bomen, het parkeerterrein en het buurhuis staan op hun plek op basis van een satellietfoto. Hoe ze eruitzien, is geschat.
- **Anders dan getekend:** de vijf tafeltennistafels staan allemaal in dezelfde richting en gelijk verdeeld over de zaal.
- **Zelf toegevoegd:** een groot deel van de inrichting, de mensen, het orkest, de auto's en lantaarns, de plafondlampen, de plafondplaten, de leuning en het hek bij de tussenvloer, de lucht en de horizon.
- **Licht en materialen:** een sfeerbeeld, geen lichtberekening.

## Let op

Dit is een kijkmodel en geen bouwtekening. Neem er geen maten uit over en laat een deskundige het ontwerp beoordelen voordat het voor de bouw wordt gebruikt.

De bouwplannen zijn openbaar te vinden op de website van De Driesprong. De auteursrechten op de oorspronkelijke tekeningen blijven bij de makers.

## Techniek en documentatie

De `index.html` in de hoofdmap is het eindproduct: één bestand met [three.js](https://threejs.org) (MIT-licentie) en het vooraf doorgerekende licht erin. De bron staat in `bron/`, de scripts in `gereedschap/`.

- [Opbouw](docs/opbouw.md): waar staat wat, en wat pas je waar aan
- [Opnieuw bouwen](docs/opnieuw-bouwen.md): van script naar pagina
- [Beslissingen](docs/beslissingen.md): waarom het is zoals het is
- [Plan voor modules](docs/plan-modules.md): de verkenning om de code op te splitsen
- [Wijzigingen](docs/wijzigingen.md): wat er per datum veranderde
