# OmniTechs • Open source tools voor 3D-printen

[English](README.md) · [Nederlands](README.nl.md) · [Deutsch](README.de.md) · [Français](README.fr.md)

Kies een lokaal hulpmiddel voor je volgende print. Elk project heeft eigen broncode, voorbeelden en tests.

![Voorbeeld · OmniTechs • Open source tools voor 3D-printen](coupons.png)

## Kies een project

| Taak | Project | Vereist | Resultaat |
|---|---|---|---|
| Passingen meten met FDM Fit Lab | [fdm-fit-lab](https://github.com/omnitechs/fdm-fit-lab/blob/main/README.nl.md) | OpenSCAD, Node 24 | Meet gaten, speling en klikverbindingen met zes OpenSCAD-proefstukken en een CSV-analyse. |
| STL controleren en repareren | [stl-check-repair](https://github.com/omnitechs/stl-check-repair/blob/main/README.nl.md) | Node 24 | Controleer lokaal de topologie van ASCII- en binaire STL-bestanden. Verwijder dubbele en gedegenereerde vlakken en vergelijk de controle vóór en na afloop. |
| Printkosten berekenen | [print-cost-notebook](https://github.com/omnitechs/print-cost-notebook/blob/main/README.nl.md) | Node 24 | Bereken filamentmassa, energie, machinetijd en instelkosten voor een serie FDM-onderdelen met je eigen gegevens. |
| Parametrische onderdelen ontwerpen | [parametric-print-parts](https://github.com/omnitechs/parametric-print-parts/blob/main/README.nl.md) | Node 24, OpenSCAD | Genereer OpenSCAD-code en JSON-recepten uit twaalf instelbare sjablonen. |
| Onderdelen maken in Fusion | [fusion-recipe-studio](https://github.com/omnitechs/fusion-recipe-studio/blob/main/README.nl.md) | Autodesk Fusion | Bouw een lokaal JSON-ontwerp in Autodesk Fusion en exporteer STL, STEP en een geometrisch rapport. |
| Bolvormige lithofaan maken | [spherical-lithophane](https://github.com/omnitechs/spherical-lithophane/blob/main/README.nl.md) | Node 24 | Zet één foto om in twee eenkleurige STL-halfronden en een verbindingsring voor een verlichte hanger. |
| Lithofaan in vier kleuren | [colour-lithophane](https://github.com/omnitechs/colour-lithophane/blob/main/README.nl.md) | Python 3.12, optionele webeditor | Zet een foto om in een bolvormige lithofaan en exporteer uitgelijnde 3MF-delen voor meerdere materialen. |
| QR- en NFC-label maken | [qr-nfc-stl](https://github.com/omnitechs/qr-nfc-stl/blob/main/README.nl.md) | Node 24 | Maak een hanger of bordje met een verhoogde QR-code en een ingesloten vak voor een NFC-sticker. |
| Mechanica van een print onderzoeken | [print-mechanics](https://github.com/omnitechs/print-mechanics/blob/main/README.nl.md) | Python 3.12 | Bekijk STL- en OBJ-geometrie, vergelijk printrichtingen en verken lineair-elastische belastingen in je lokale browser. |
| Camerabeelden lokaal controleren | [print-vision-local](https://github.com/omnitechs/print-vision-local/blob/main/README.nl.md) | Python 3.12, Node 24, Obico | Controleer JPEG-beelden op losgeraakt filament met de spaghettidetector van Obico. De lokale dienst gebruikt de CPU en een toegangstoken. |

## Eerste proef

Probeer de CSV-demo met het meetpakket. Een gat van 5 mm met metingen van 4,8 en 4,9 mm is gemiddeld 0,15 mm te klein. Print eigen proefstukken en herhaal de metingen. Noteer printer, materiaalpartij en slicerprofiel samen. Neem de fictieve correctie nooit over.

Maak de parametrische opbergdoos, render in OpenSCAD en controleer de geëxporteerde STL. Vergelijk breedte, diepte en hoogte vóór het slicen. Bereken de seriekosten met je eigen gegevens.

Elke handleiding beschrijft installatie, tests, voorbeelden en grenzen. Kies Releases voor een vaste versie. Softwaretests garanderen geen fysieke eigenschappen of draagkracht. Fusion vereist een aparte installatie. Het detectiemodel komt van Obico. [Machineleesbare lijst](projects.json).

## Lokaal testen

Voer na de installatie deze opdrachten uit in de hoofdmap van het project.

```sh
python check.py
```

## Herkomst en documentatie

Ontwikkeld door [OmniTechs](https://omnitechs.nl/) in Nederland. [Lees de handleiding](https://omnitechs.nl/open-source-3d-printtools) · [3D-printservice](https://omnitechs.nl/3d-printservice)

[Versies](https://github.com/omnitechs/open-print-tools/releases) · [Bijdragen](CONTRIBUTING.md) · [Citeren](CITATION.cff) · [MIT-licentie](LICENSE)
