# Architecture

`image_extract.py` handles perspective rectification, grid fallback, and binary masks.

`motifs.py` contains original vector-like Indian rangoli motif definitions. It does not download or copy third-party STL files.

`pipeline.py` packs image-derived masks onto plates.

`motif_plates.py` packs the built-in motif library onto plates.

`mesh.py` converts masks into printable STL geometry.

`validation.py` uses optional mesh tooling to report bounds, volume, connected components, and manifold status.

The optional `quality` extra provides OpenCV, scikit-image, trimesh, and Manifold. Future image jobs can use OpenCV/scikit-image for contour cleanup, trimesh for mesh repair/export, and Manifold for robust boolean operations.
