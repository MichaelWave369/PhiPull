# Component requirements / procurement worksheet

**No supplier, part number or load rating has been approved.** These are selection requirements, not a shopping list or build instruction. The CAD study uses arbitrary package envelopes for discussion only.

| Subsystem | Candidate class | Evidence required before selection |
|---|---|---|
| Drive interface | Commercial steel drill-compatible coupling | Compatibility, torque/speed limits, retention, failure containment |
| Limiter | Adjustable mechanical torque limiter with repeatable slip | Calibrated incoming line peak tension across speed, tail load, stall, temperature and wear |
| Capstan | Metal drum compatible with selected line | Traction, line wear, effective radius, safe surface, shaft/bearing calculation |
| Collection | Independently limited low-tension take-up | Tail tension bounds at empty/full reel, jam behavior, controlled disengagement |
| Frame | Engineered metal support and reaction fixture | Worst-case torque and line loading, attachment and fastener review |
| Enclosure | Reviewed guard / containment | Access prevention, fragment and line containment, maintenance isolation |
| Guides | Rated smooth rollers or guides | Compatible bend radius, wear and retention, safe entry and exit |
| Instrumentation | Calibrated incoming-line tension and speed measurement | Range, uncertainty, sampling bandwidth, peak capture, calibration traceability |

Record candidate supplier, SKU, datasheet revision, dimensions, rated envelope, limitations, reviewer and status for each item. Do not purchase or build from illustrative CAD dimensions alone.

## Open mechanical decisions

- Drill compatibility and allowable reaction mounting.
- Selected pull-string material and diameter; compatible capstan and guides.
- Independent collection mechanism (not rigidly coupled to the capstan).
- Line path and guard access geometry; controlled removal of stored line energy.
- Cable-specific permitted load, transient margin and verification method.
- Handedness, carrying size, and service access.
- Complete tolerance, fatigue, thermal, shaft, bearing, fastener and containment analysis.

## Static fit study acceptance

Inspect the unpowered envelope arrangement; record clearance around a representative drill and planned service areas. No mounted or rotating drill, line loading, or field trial. The generated geometric checks cover only the two ideal drum envelopes and base footprint, not the complete assembly.
