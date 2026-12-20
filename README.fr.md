# OmniTechs • Outils open source pour l’impression 3D

[English](README.md) · [Nederlands](README.nl.md) · [Deutsch](README.de.md) · [Français](README.fr.md)

Choisissez un outil local pour votre prochaine impression. Chaque projet propose son code source, ses exemples et ses tests.

![Aperçu · OmniTechs • Outils open source pour l’impression 3D](coupons.png)

## Choisir un projet

| Tâche | Projet | Prérequis | Résultat |
|---|---|---|---|
| Mesurer les ajustements avec FDM Fit Lab | [fdm-fit-lab](https://github.com/omnitechs/fdm-fit-lab/blob/main/README.fr.md) | OpenSCAD, Node 24 | Mesurez trous, jeux et clips avec six éprouvettes OpenSCAD et une analyse CSV. |
| Vérifier et réparer un STL | [stl-check-repair](https://github.com/omnitechs/stl-check-repair/blob/main/README.fr.md) | Node 24 | Examinez localement la topologie d’un STL ASCII ou binaire. Supprimez les faces en double ou dégénérées et comparez les résultats avant et après correction. |
| Calculer le coût d’impression | [print-cost-notebook](https://github.com/omnitechs/print-cost-notebook/blob/main/README.fr.md) | Node 24 | Calculez la masse de filament, l’énergie, le temps machine et les frais de préparation d’un lot FDM avec vos données. |
| Concevoir des pièces paramétriques | [parametric-print-parts](https://github.com/omnitechs/parametric-print-parts/blob/main/README.fr.md) | Node 24, OpenSCAD | Générez du code OpenSCAD et des recettes JSON à partir de douze modèles configurables. |
| Créer des pièces dans Fusion | [fusion-recipe-studio](https://github.com/omnitechs/fusion-recipe-studio/blob/main/README.fr.md) | Autodesk Fusion | Créez un modèle dans Autodesk Fusion à partir d’un JSON local et exportez un STL, un STEP et un rapport géométrique. |
| Créer une lithophanie sphérique | [spherical-lithophane](https://github.com/omnitechs/spherical-lithophane/blob/main/README.fr.md) | Node 24 | Transformez une photo en deux hémisphères STL monochromes et une bague de raccordement pour une décoration rétroéclairée. |
| Lithophanie en quatre couleurs | [colour-lithophane](https://github.com/omnitechs/colour-lithophane/blob/main/README.fr.md) | Python 3.12, éditeur web facultatif | Appliquez une photo sur une sphère et exportez des pièces 3MF alignées pour l’impression multimatériau. |
| Créer une étiquette QR et NFC | [qr-nfc-stl](https://github.com/omnitechs/qr-nfc-stl/blob/main/README.fr.md) | Node 24 | Créez un porte-clés ou une plaque avec un code QR en relief et une cavité fermée pour un autocollant NFC. |
| Étudier la mécanique d’une pièce | [print-mechanics](https://github.com/omnitechs/print-mechanics/blob/main/README.fr.md) | Python 3.12 | Examinez la géométrie STL et OBJ, comparez les orientations et simulez des charges en élasticité linéaire dans votre navigateur local. |
| Analyser les images en local | [print-vision-local](https://github.com/omnitechs/print-vision-local/blob/main/README.fr.md) | Python 3.12, Node 24, Obico | Détectez les amas de filament sur des JPEG avec le détecteur de spaghettis d’Obico. Le service local utilise le processeur et un jeton d’accès. |

## Premier essai

Essayez le CSV du kit de mesure. Pour un trou de 5 mm, les relevés de 4,8 et 4,9 mm indiquent un écart moyen de 0,15 mm en moins. Imprimez vos éprouvettes et répétez les mesures. Notez ensemble imprimante, lot et profil de tranchage. N’appliquez jamais la correction fictive.

Générez la boîte paramétrique, lancez le rendu dans OpenSCAD et contrôlez le STL exporté. Comparez largeur, profondeur et hauteur avant tranchage. Estimez le coût du lot avec vos valeurs.

Chaque guide présente installation, tests, exemples et limites. Choisissez Releases pour une version fixe. Les tests logiciels ne certifient ni impression, ni propriétés du matériau, ni résistance. Fusion s’installe séparément. Le modèle de détection vient d’Obico. [Liste structurée](projects.json).

## Tests en local

Après installation, lancez les tests à la racine du projet.

```sh
python check.py
```

## Origine et documentation

Développé par [OmniTechs](https://omnitechs.nl/fr) aux Pays-Bas. [Consulter le guide](https://omnitechs.nl/fr/outils-open-source-pour-l-impression-3d) · [Impression 3D](https://omnitechs.nl/fr/impression-3d-en-ligne)

[Versions](https://github.com/omnitechs/open-print-tools/releases) · [Contribuer](CONTRIBUTING.md) · [Citer ce logiciel](CITATION.cff) · [Licence MIT](LICENSE)
