# Configuration

```json
{
  "plate": {"width_mm": 180, "depth_mm": 180, "height_mm": 180, "count": 3, "margin_mm": 4, "gap_mm": 4},
  "panel": {"width_mm": 84, "depth_mm": 84, "thickness_mm": 2.6},
  "filament": {"material": "PETG", "color": "black", "workflow": "single"}
}
```

For photo-based extraction, add `extraction.source_quads`: one clockwise four-point quadrilateral per stencil in source-image pixels. This is more faithful than automatic grid cropping for perspective photographs.

For multi-color work, use `workflow` values such as `single`, `separate_parts`, or `layer_change`. The generator records the color plan and creates organized STL packages; it does not create a proprietary Bambu multi-material project automatically.

```bash
python -m garrys_3d_print_hub motifs --config examples/fresh_indian_rangoli.json --output output
python -m garrys_3d_print_hub generate --image input.webp --config examples/rangoli_photo.json --output output
python -m garrys_3d_print_hub validate --stl output/plate_1/plate_1.stl
```
