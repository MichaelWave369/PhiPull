# Mechanical concept

## Proposed path
Drill -> metal drive coupling -> independent mechanical overload limiter -> metal capstan.
Pull string -> guarded inlet -> capstan -> separately limited take-up reel.
Reaction loads -> engineered metal frame -> verified fixture.
A load sensor on the incoming line can record tension but is not the sole protective device.

## Trade study
- Direct spool: simplest, but line speed and force change with winding radius; difficult to bound transient loads and prevent tangles.
- Fixed-radius capstan + collection: preferred candidate because the nominal force difference and speed are easier to model; added guard, traction, tail tension and take-up complexity.
- Commercial rated puller: benchmark and preferred for actual work until a prototype is validated. High-force industrial tools are not automatically suitable for delicate data cable.

The capstan does not set absolute incoming tension by itself: tail tension adds to the ideal torque/radius force difference. Friction, wrap, slip, inertia, jams and stored line energy matter. A drill clutch is not a calibrated cable-tension limiter.

## Packaging assumptions (not fabrication dimensions)
60 mm capstan envelope, 90 mm collection envelope, 160 x 115 mm original body envelope; the second-generation static study has a 220 x 200 mm base footprint. Static mockup only. Actual line radius, flange size, bearing/shaft sizing, guarding, mount capacity, temperature, wear and clutch settings remain unresolved.

See [tension-control.md](tension-control.md) for static uncertainty and traction modeling, and unresolved component evidence.

## Materials
Metal for all torque/load/reaction paths, rated components selected after calculations and review. Printed parts initially only for detached fit studies; any eventual guard needs independent containment and impact review. No printed chuck shank, powered spool or load-bearing bracket.

## References / prior art
- Greenlee G1 Versi-Tugger: https://www.greenlee.com/us/en/g1-versi-tugger
- Belden 2142A example cable datasheet: https://catalog.belden.com/index.cfm?event=pd&p=PF_2142A
  (25 lbf listed for that specific product; do not apply it universally.)
