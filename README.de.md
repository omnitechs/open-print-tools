# OmniTechs • Open-Source-Tools für den 3D-Druck

[English](README.md) · [Nederlands](README.nl.md) · [Deutsch](README.de.md) · [Français](README.fr.md)

Wähle ein lokales Werkzeug für deinen nächsten Druck. Jedes Projekt hat eigenen Quellcode, Beispiele und Tests.

![Vorschau · OmniTechs • Open-Source-Tools für den 3D-Druck](coupons.png)

## Projekt auswählen

| Aufgabe | Projekt | Voraussetzung | Ergebnis |
|---|---|---|---|
| Passungen mit FDM Fit Lab messen | [fdm-fit-lab](https://github.com/omnitechs/fdm-fit-lab/blob/main/README.de.md) | OpenSCAD, Node 24 | Miss Bohrungen, Spiel und Schnappverbindungen mit sechs OpenSCAD-Prüfkörpern und einer CSV-Auswertung. |
| STL prüfen und reparieren | [stl-check-repair](https://github.com/omnitechs/stl-check-repair/blob/main/README.de.md) | Node 24 | Prüfe die Topologie von ASCII- und Binär-STL lokal. Entferne doppelte oder entartete Flächen und vergleiche die Befunde vor und nach der Bereinigung. |
| Druckkosten berechnen | [print-cost-notebook](https://github.com/omnitechs/print-cost-notebook/blob/main/README.de.md) | Node 24 | Berechne Filamentmasse, Energie, Maschinenzeit und Rüstkosten einer FDM-Serie mit eigenen Werten. |
| Parametrische Bauteile entwerfen | [parametric-print-parts](https://github.com/omnitechs/parametric-print-parts/blob/main/README.de.md) | Node 24, OpenSCAD | Erzeuge OpenSCAD-Code und JSON-Baupläne aus zwölf anpassbaren Vorlagen. |
| Bauteile in Fusion erzeugen | [fusion-recipe-studio](https://github.com/omnitechs/fusion-recipe-studio/blob/main/README.de.md) | Autodesk Fusion | Erstelle in Autodesk Fusion ein Modell aus einer lokalen JSON-Datei und exportiere STL, STEP und einen Geometriebericht. |
| Kugelförmige Lithophanie erstellen | [spherical-lithophane](https://github.com/omnitechs/spherical-lithophane/blob/main/README.de.md) | Node 24 | Erzeuge aus einem Foto zwei einfarbige STL-Halbkugeln und einen Verbindungsring für einen von innen beleuchteten Anhänger. |
| Vierfarbige Lithophanie | [colour-lithophane](https://github.com/omnitechs/colour-lithophane/blob/main/README.de.md) | Python 3.12, optionaler Webeditor | Übertrage ein Foto auf eine Kugel und exportiere ausgerichtete 3MF-Teile für den Mehrmaterialdruck. |
| QR- und NFC-Anhänger erstellen | [qr-nfc-stl](https://github.com/omnitechs/qr-nfc-stl/blob/main/README.de.md) | Node 24 | Erstelle einen Anhänger oder ein Schild mit erhabenem QR-Code und einer geschlossenen Aussparung für einen NFC-Aufkleber. |
| Druckteile mechanisch untersuchen | [print-mechanics](https://github.com/omnitechs/print-mechanics/blob/main/README.de.md) | Python 3.12 | Prüfe STL- und OBJ-Geometrie, vergleiche Druckrichtungen und untersuche linear-elastische Lastfälle lokal im Browser. |
| Kamerabilder lokal prüfen | [print-vision-local](https://github.com/omnitechs/print-vision-local/blob/main/README.de.md) | Python 3.12, Node 24, Obico | Prüfe JPEG-Bilder mit dem Spaghetti-Detektor von Obico auf Filamentknäuel. Der lokale CPU-Dienst ist durch ein Token geschützt. |

## Erster Versuch

Teste die CSV-Demo des Prüfsatzes. Eine 5-mm-Bohrung mit Messwerten von 4,8 und 4,9 mm ist im Mittel 0,15 mm zu klein. Drucke eigene Prüfkörper und wiederhole die Messungen. Halte Drucker, Charge und Slicerprofil zusammen fest. Übernimm nie die fiktive Korrektur.

Erzeuge die parametrische Box, rendere in OpenSCAD und prüfe die exportierte STL. Vergleiche Breite, Tiefe und Höhe vor dem Slicen. Berechne die Serienkosten mit eigenen Daten.

Jede Anleitung beschreibt Einrichtung, Tests, Beispiele und Grenzen. Unter Releases findest du feste Versionen. Softwaretests bestätigen weder Druckqualität noch Materialeigenschaften oder Tragfähigkeit. Fusion erfordert eine eigene Installation. Das Modell stammt von Obico. [Maschinenlesbare Liste](projects.json).

## Lokal testen

Führe die Tests nach der Installation im Projektverzeichnis aus.

```sh
python check.py
```

## Herkunft und Dokumentation

Entwickelt von [OmniTechs](https://omnitechs.nl/de) in den Niederlanden. [Zum Leitfaden](https://omnitechs.nl/de/open-source-tools-fuer-den-3d-druck) · [3D-Druck-Service](https://omnitechs.nl/de/3d-druck-service)

[Versionen](https://github.com/omnitechs/open-print-tools/releases) · [Mitmachen](CONTRIBUTING.md) · [Zitieren](CITATION.cff) · [MIT-Lizenz](LICENSE)
