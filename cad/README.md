# Static packaging mockups

- `layout.scad`: original concept envelope retained for comparison.
- `fit_study.scad`: second-generation parallel-axis arrangement, with independent collection envelope. Open in OpenSCAD; toggle `exploded` to inspect separated subsystems. Preview cover is a transparent reference volume, not an actual guard.
- `fit_dimensions.json`: single source of nominal placeholder dimensions in millimeters.
- `fit_parameters.scad`: generated parameter file. Regenerate with `python -m model.fit_layout` from the repository root.

The base top is Z=0 and both drum axes are parallel to X. The fit model checks conservative clearance between the two drum envelopes and the base. The nominal radial envelope separation is about 16.6 mm; it is not a manufacturing or safety clearance. The drill body and limiter are illustrative, and the line route and take-up mechanism are unresolved.

No holes, shaft fits, threads, or drive interfaces are specified. These models are intentionally not functional assemblies, guards, or production STLs. Use only for detached static fit discussions. Do not chuck, rotate, load or attach any printed shapes to a drill. Actual design requires engineering review and validated components.
