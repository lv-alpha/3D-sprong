# Beslissingen

Waarom de wandeling is zoals hij is. Nieuwe beslissingen komen onderaan.

## 27 december 2026

**1. Een aparte wandelapp naast het 3D-model.** Het gebouw is eerst nagebouwd in Claude 3D Builds. Daar kun je omheen draaien, maar niet doorheen lopen. Daarom is er een eigen webpagina met three.js.

**2. Eén los bestand.** Alles zit in `index.html`, ook de 3D-bibliotheek. Het werkt daardoor op elke server, met dubbelklikken en zonder internet.

**3. Three.js als ES-module.** De oude manier van laden gaf een waarschuwing en verdwijnt uit de bibliotheek. De versie staat vast op 0.160.0.

**4. Licht vooraf berekenen.** Weerkaatsing van licht is te zwaar om live te rekenen op een telefoon. Alleen de zon en haar schaduw worden live getekend.

**5. De demo gaat alleen door deuren.** De eerste route liep door de schuifpuien, en dat zag eruit als door een raam lopen. De route begint en eindigt bij de hoofdingang, met de techniekruimte als laatste. Het script controleert elke route op ramen.

**6. Vijf tafeltennistafels in dezelfde richting.** Op de tekening staat de middelste gedraaid. Op verzoek staan ze alle vijf gelijk en gelijk verdeeld over de zaal. Dit wijkt bewust af van de tekening.

**7. Twee keer licht, met en zonder inrichting.** Anders blijven de schaduwen van meubels op de vloer staan als je de inrichting uitzet.

**8. Omgeving op basis van een satellietfoto.** Weg, vaart, bomen, parkeerterrein en buurhuis staan op hun plek. De foto zelf is niet gebruikt in de app en staat niet in deze repository.

**9. Openbaar.** De bouwplannen staan al openbaar op de website van De Driesprong. De tekeningen zelf staan niet in deze repository.

## 28 december 2026

**10. Vier knopjes in plaats van een vast paneel.** Kaart, Opties, Ruimtes en Demo klappen in en uit, zodat je op een klein scherm meer van het gebouw ziet.

**11. Bronbestanden op GitHub.** Tot nu toe stond hier alleen het eindproduct. De scripts voor gebouw, inrichting, licht en route stonden nergens veilig. Ze staan nu in `gereedschap/`, met de broncode van de pagina in `bron/`.

**12. De code opsplitsen in modules: verkend, nog niet besloten.** Zie [plan-modules.md](plan-modules.md).

**13. Een verborgen spelletje.** Er zit een kleine verrassing in de app, los van de bouwplannen. Bezoekers die hem niet vinden merken er niets van, en de demowandeling slaat hem over. De code staat in `bron/index.html` onder het kopje Easter egg. De voortgang staat alleen in de browser van de bezoeker.

**14. Buitendeuren van de muziekzaal en de kantine.** Op de tekening zitten rechts in de glaspui van de muziekzaal dubbele deuren (transport en vluchtweg) en naast de bar in de kantine een enkele deur naar het parkeerterrein. Ze stonden als vaste panelen in het model en zijn nu vleugels die naar buiten draaien. Dat gebeurt bij het laden, met de lijst `UITDEUREN` in `bron/index.html`, zodat het licht niet opnieuw berekend hoefde te worden. De vorm van grepen en duwstangen is eigen invulling. De meterkast blijft bewust dicht.
