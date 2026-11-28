# Φ PhiPull

Open-source research toward a compact, drill-powered pull-string retrieval tool for low-voltage network installation.

**Status: concept / nonfunctional fit mockup only. No powered prototype, load rating, certification or field-use approval.**

## Design direction
A fixed-radius metal capstan transfers force from a cordless drill through an independently calibrated mechanical limiter. A separate low-tension collection reel stores the incoming line. A rigid metal frame reacts torque; a guard isolates rotating and pinch points. The drill retrieves pull string, not the installed cable. No unattended or latched operation.

- [Architecture and alternatives](docs/architecture.md)
- [Safety and validation gates](docs/validation.md)
- [CAD fit study](cad/README.md)
- [Idealized force model](model/pull_math.py)
- [Tension control and sensitivity study](docs/tension-control.md)
- [Static interval model](model/tension_envelope.py)
- [Procurement research and budget](docs/procurement-study.md)

## Development
Python 3.10+ (standard library only): `python -m unittest discover -s tests -v`.
Open `cad/layout.scad` in OpenSCAD to view a static packaging study. Its intentionally solid drive placeholder is not a chuck adapter. Do not use printed geometry in a powered assembly.

## Roadmap
1. Fit mockup and requirements review.
2. Qualified mechanical design review, component selection and guarded instrumented fixture.
3. Controlled bench verification, fault testing and cable certification.
4. Field pilot only after documented review; optional tension/length logging later.

Existing LICENSE is retained. The project is not affiliated with tool manufacturers.
