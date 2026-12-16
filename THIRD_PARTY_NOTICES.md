# Third-party notices

The core package currently depends on NumPy and Pillow. Optional quality tooling is declared under the `quality` extra:

| Project | Intended use | License |
| --- | --- | --- |
| NumPy | numerical arrays and mask operations | BSD-3-Clause |
| Pillow | image I/O and raster drawing | HPND / PIL license family |
| OpenCV | optional contours and perspective cleanup | Apache-2.0 for 4.5+ |
| scikit-image | optional morphology and measurements | BSD-3-Clause |
| trimesh | optional mesh validation and export | MIT |
| Manifold | optional robust boolean geometry | Apache-2.0 |

The project does not redistribute these dependencies. Install them from their official package channels and review their current license files when distributing a bundled application.
