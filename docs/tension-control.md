# Phase 3: capstan and limiter sensitivity study

**Research only. No approved torque, pulling tension, speed, material, wrap count or clutch setting.** This document and its numerical model cannot establish a safe operating envelope.

## Independent functions

- The capstan transfers shaft torque into a difference between incoming and outgoing line tensions.
- An independently calibrated mechanical limiter is required; a drill's numbered clutch setting is not a verified shaft torque limit.
- Collection must not be a rigidly driven continuation of the capstan; its tail tension adds to incoming tension, and can change with fill, drag or jam.
- The incoming-line measurement must capture peaks independently of the drive. Software logging is not a safety control.

## Static sensitivity equations

With positive effective radius r (meters), transmitted shaft torque M (N m), tail tension T (N), shaft speed n (rpm), ideal no-slip steady state gives incoming tension F = M/r + T and speed v = 2 pi r n / 60.

For independently bounded hypothetical inputs the largest ideal F is M_max/r_min + T_max. The smallest is M_min/r_max + T_min. Speed extremes occur at matching radius and speed extremes. The force and speed maxima need not occur in the same state. These are arithmetic corners, not guaranteed physical upper bounds.

For a specified positive incoming/tail tension pair, the ideal Euler-Eytelwein traction criterion is log(F/T) <= mu theta. The model returns the log difference using separately provided friction and contact angle. No assumed coefficient, wrap count or operational recommendation is encoded. Wet/dirty line, wear, varying effective radius and unknown contact geometry invalidate simple ideal predictions.

A comparison value supplied by a caller produces signed static headroom; positive headroom is not a safety result. The software rejects missing/invalid numerical domains rather than inventing defaults.

## Evidence needed before component selection

| Question | Evidence |
|---|---|
| Actual shaft torque variation | Supplier limits and qualified calibration across load, speed, temperature, wear |
| Effective radius | Measured compatible line geometry and tolerance |
| Collection tension | Empty/full reel behavior and independent limit, including fault states |
| Traction | Qualified material/contact evidence and controlled validation |
| Dynamic peak | Instrumented transient measurements with traceable calibration |
| Cable limit | Exact product datasheet and reviewed installation requirements |
| Reaction and containment | Qualified frame, coupling, guarding and fixture analysis |

A stalled shaft can still transmit force. Stored energy, backlash, motor inertia, sudden release, jams and limiter response time are omitted from the static model. Do not derive a clutch adjustment or field procedure from its output.

## Verification

Run `python -m unittest discover -s tests -v`. The tests enumerate static input corners, verify tail and radius effects, test traction arithmetic, and reject invalid values. Test inputs are synthetic numerical fixtures, not design recommendations. Passing tests establish mathematical consistency only. Gates in [validation.md](validation.md) remain open.
