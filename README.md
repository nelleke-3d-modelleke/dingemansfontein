# Fontein van Janus Dingemans, Bergen op Zoom – FreeCAD-model

<a href="https://nelleke-3d-modelleke.github.io/dingemansfontein/"><img src="https://raw.githubusercontent.com/nelleke-3d-modelleke/.github/main/profile/beeld/logo.png" align="right" width="130" alt="Nelleke 3D Modelleke"></a>

**[Vlieg rond dit model in je browser](https://nelleke-3d-modelleke.github.io/dingemansfontein/)**

![dingemansfontein](renders/geheel.png)

Smeedijzeren neogotische fontein uit 1914 van kunstsmid Janus Dingemans, op de rotonde aan de Burgemeester Stulemeijerlaan. In 1915 geplaatst bij de Sint-Josephkerk, in 1922 verhuisd naar deze plek. Rijksmonument 517151. Het model toont de toestand na de restauratie van 2018-2019: groen ijzerwerk met vergulde draken, koppen en bloemknoppen.

- `model/Dingemansfontein.FCStd` – mm, x = oost, y = noord, z = 0 = gras aan de voet van de kom (NAP + 13,4 m), oorsprong = hart van de fontein.
- `scripts/`: `bouw.sh`, `inkleuren.py`, `renders.sh`. Krullen, dieren en knoppen komen uit `vrij.py`.

## Bronnen
- [Monumentenregister 517151](https://monumentenregister.cultureelerfgoed.nl/monumenten/517151)
- [Albert Hagenaars over de restauratie](http://www.alberthagenaars.nl/laatstenieuws/fontein.htm) (foto's van 2019 alleen ter vergelijking gebruikt, niet opgenomen)
- Foto's op Wikimedia Commons: Rijksdienst voor het Cultureel Erfgoed (1978, CC BY-SA 4.0) en anderen, zie `referentie/commons.json`
- PDOK: laserhoogte (AHN) en luchtfoto 2024

## Maten
- Plaats, stand, doorsnede van de kom (3,2 m), gazon en klinkervlakte uit de luchtfoto; verloop van het gazon uit de laserhoogte.
- Hoogte van sokkel en toren teruggerekend uit foto's, met de kom als maat: 4,4 m tot de top, ca. ± 0,1 m. In de geraadpleegde bronnen staan geen maten.

## Aangenomen
- Vormen van draken, koppen en kikkers (met de hand nagevormd), de zijden die op geen foto staan (gelijk aan de andere), diepte van de kom. Waterstralen, spetters, schuim en golfjes zijn berekend als vrije worp, niet opgemeten.


## Licentie
[CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.nl): vrij te gebruiken en aan te passen met naamsvermelding (*nelleke-3d-modelleke*), niet commercieel. Gemaakt met hulp van Claude.

Uitgezonderd zijn gegevens van anderen, die hun eigen voorwaarden houden: hoogtekaart AHN en BAG (open data), luchtfoto's van Beeldmateriaal.nl via PDOK (CC BY 4.0, uitsnede) en buurpanden 3DBAG (CC BY 4.0, 3D geoinformation / 3DGI).

De foto's in `referentie/` zijn niet opgenomen, omdat de rechten bij de makers liggen. Herkomst en licentie van de Commons-foto's staan in `referentie/commons.json`.

## Bijwerken
Het FreeCAD-bestand in `model/` is de bron. Na een push leest GitHub het opnieuw in en werkt het de [pagina op de site](https://nelleke-3d-modelleke.github.io/dingemansfontein/) bij, met de 3D-weergave. De beelden in `renders/` maak je zelf opnieuw met de [tooling](https://github.com/nelleke-3d-modelleke/tooling) (`scene`, daarna `render` of `renders`); FreeCAD en Blender zitten daarin. Let op: `bouw` maakt het model opnieuw uit de scripts en overschrijft wijzigingen die met de hand in FreeCAD zijn gedaan.
