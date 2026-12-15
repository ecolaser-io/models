# Ecolaser models

Bird detection models for Ecolaser units. Each model has a folder with its
recipe: where it comes from, how it is made, and how the units read it.
Models we convert ourselves are published here as releases; units download
the release file at the URL their app version pins, with its size and
SHA-256. Models with an official ONNX file are fetched from upstream.

| Model | Recipe | Release | License |
|---|---|---|---|
| YOLOX-s | `yolox_s/recipe.json` | upstream | Apache-2.0 |
| D-FINE-N | `dfine_n/recipe.json` | `dfine_n-1` | Apache-2.0 |

## Making a file

    python3 export.py dfine_n/recipe.json --out build/dfine_n

Then check it with the forge in the ecolaser repo, which runs it with the
units' own decoder on reference frames and writes the pin:

    build/dfine_n/venv/bin/python ../ecolaser/scripts/model_forge/forge.py \
      check build/dfine_n/dfine_n.onnx dfine_n/recipe.json

`stubs/` stands in for modules an upstream export imports but never needs.
Each converted model's folder holds the upstream license and its notes.
