# Safety case and verification gates

All gates are open. This repository does not authorize assembly or powered tests.

| Hazard | Required control / evidence |
|---|---|
| Excess cable tension | Cable-specific manufacturer limits; calibrated independent limiter; instrument incoming line, including worst transient and tail tension |
| Entanglement and pinch | Engineered guarding, safe inlet and exit, no reachable rotating parts; no gloves/loose clothing near rotation |
| Mount failure / reaction torque | Reviewed metal load path and fixture; verified fasteners and containment |
| Line break / recoil | Rated compatible line, exclusion zone, containment, stop and controlled de-tension procedure |
| Unexpected start / stall | Hold-to-run, independent power isolation, no automatic restart, jam/restart and stop tests |
| Overhead / electrical hazards | No ladder, overhead, occupied ceiling or energized conduit tests; no lifting people or loads |
| Cable damage | Respect bend radius, pulling grip and routing requirements; post-pull certification appropriate to cable type |

## Gate A: static
Review clearances, handedness, access, line path and intended fixture. No drill connected. Mockup is not protective equipment.

Static model outputs and positive static headroom are not physical peak-tension bounds. See [tension-control.md](tension-control.md) for limitations and required evidence.

## Gate B: before powered bench testing
Qualified mechanical review of the complete assembly, rated hardware, limiter and containment; documented test procedure, force/speed limits and emergency isolation. Limits must be derived from actual cable, line, fixture and hardware ratings with margin, not the illustrative calculator.

## Gate C: guarded bench tests (only after B)
Instrumented sacrificial line in a secured fixture; remote observation behind suitable protection. Verify no-load behavior, increasing load, peak tension, limiter repeatability, tail tension variation, jam, stop, power loss, wear and thermal behavior. No intentional failures outside qualified containment. Record calibration, component revisions, conditions, peak values and pass/fail. Stop on abnormal behavior.

## Gate D: application validation
Independent review of recorded results, defined operating envelope, maintenance, training and applicable requirements. Compare installed cable against manufacturer limits and certification results. No field pilot until approved.

## Evidence template
Date; revision; operator/reviewer; drill and gear; cable/line datasheets; fixture; calibration; commanded speed; measured peak tension; stop behavior; anomalies; result; corrective action.
