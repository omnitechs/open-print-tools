# OmniTechs • Open 3D printing tools

[English](README.md) · [Nederlands](README.nl.md) · [Deutsch](README.de.md) · [Français](README.fr.md)

Choose a local tool for your next print. Each project has independent source downloads, examples and tests.

![Rendered hole gauge and overhang test from FDM Fit Lab](coupons.png)

## Choose a starting point

| Task | Repository | Requirements | Output |
|---|---|---|---|
| Measure a fit | [fdm-fit-lab](https://github.com/omnitechs/fdm-fit-lab) | OpenSCAD, Node 24 | Six coupons and a CSV report |
| Find a broken mesh | [stl-check-repair](https://github.com/omnitechs/stl-check-repair) | Node 24 | STL topology and conservative cleanup |
| Estimate a batch | [print-cost-notebook](https://github.com/omnitechs/print-cost-notebook) | Node 24 | Mass, energy and cost per part |
| Change a dimension | [parametric-print-parts](https://github.com/omnitechs/parametric-print-parts) | Node 24, OpenSCAD | SCAD source and JSON recipe |
| Run a design recipe | [fusion-recipe-studio](https://github.com/omnitechs/fusion-recipe-studio) | Autodesk Fusion | Local STEP and STL export |
| Print a monochrome photo | [spherical-lithophane](https://github.com/omnitechs/spherical-lithophane) | Node 24 | Two hemispheres and a ring |
| Print a colour photo | [colour-lithophane](https://github.com/omnitechs/colour-lithophane) | Python 3.12, optional web editor | Multi-part 3MF and calibration target |
| Design an NFC tag | [qr-nfc-stl](https://github.com/omnitechs/qr-nfc-stl) | Node 24 | Raised QR code and pause height |
| Compare orientations | [print-mechanics](https://github.com/omnitechs/print-mechanics) | Python 3.12 | Geometry and linear elastic analysis |
| Review a camera frame | [print-vision-local](https://github.com/omnitechs/print-vision-local) | Python 3.12, Node 24, Obico | Local JPEG inference |

## A first experiment

Start with the fit kit. Run the synthetic CSV example to see how a 5 mm hole with readings of 4.8 and 4.9 mm gives a mean undersize of 0.15 mm. Then print your own coupons and repeat the measurements. Keep printer, material batch and slicer profile together. Never transfer the synthetic correction to a real job.

For a new design, generate the storage box in Parametric Print Parts, render it in OpenSCAD and check the exported STL. Compare the intended width, depth and height before slicing. Estimate batch costs with your own inputs.

## What has been checked?

Every repository describes its own setup, limitations, tests and example. Use the Releases link in each project for a fixed source version. Code checks do not certify a print, a material property or a load rating. Fusion needs a separate host installation. The vision model comes from Obico.

[Machine-readable directory](projects.json) · [3D printing service in the Netherlands](https://omnitechs.nl/en/3d-printing-service)

## Test locally

Run from the repository root after installing the dependencies above.

```sh
python check.py
```

## Source and further reading

Built by [OmniTechs](https://omnitechs.nl/) in the Netherlands. [Read the workshop guide on selecting a printing tool](https://omnitechs.nl/en/open-source-3d-printing-tools).

[Download a release](https://github.com/omnitechs/open-print-tools/releases) · [Contribute](CONTRIBUTING.md) · [Cite this software](CITATION.cff) · [MIT license](LICENSE)
