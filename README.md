# Garry's 3D Print Hub

Convert stencil or flat artwork images into printable STL plate packages.

The tool is designed for repeatable image-to-print jobs. It asks for or reads:

- model type and source image
- printable plate width, depth, and height
- number of plates and panel size/gap/margins
- filament material, color, and single- or multi-color workflow
- stencil thickness and extraction mode

It creates one ZIP per plate containing an STL, preview PNG, manifest, and print notes.

## Quick start

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e .
python -m garrys_3d_print_hub interactive
```

To generate the clean built-in Indian rangoli motif set:

```bash
python -m garrys_3d_print_hub motifs \
  --config examples/fresh_indian_rangoli.json \
  --output output/fresh_indian_rangoli
```

Or run a saved configuration:

```bash
python -m garrys_3d_print_hub generate \
  --image path/to/stencils.webp \
  --config examples/rangoli_petg.json \
  --output output
```

For perspective photos, add `source_quads` to the JSON as four image-coordinate points per stencil, in clockwise order. This is the recommended mode when the design must stay faithful to the supplied image. If omitted, the image is divided into equal grid cells as a convenience fallback.

## Color workflows

`single` keeps one STL per plate and records one filament color. `separate_parts` keeps each panel as a separate STL component inside the plate STL and records a color assignment. `layer_change` records a suggested layer-change height for manual filament changes; it does not pretend to encode a multi-material Bambu project.

## Important limitation

Image-derived geometry is a prototype reconstruction. Shadows, perspective, blur, and occlusion can change thin bridges and openings. Always inspect the STL in Bambu Studio and test-print one panel before production use.
