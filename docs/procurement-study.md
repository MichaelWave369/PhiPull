# Phase 4: procurement research and planning budget

Source review: 2026-11-27 (US). This is not a purchase order or an approved BOM. No components are selected, and none of the physical gates are closed.

## Commercial references

- [Mach III mechanical friction limiter](https://www.machiii.com/products/mechanical-friction-torque-limiter/): investigate overload-only duty, not a continuous slipping regulator. Request duty, thermal, torque tolerance and wear information before consideration.
- [Ruland rigid couplings](https://www.ruland.com/rigid-couplings.html) and [McMaster shaft bearings](https://www.mcmaster.com/products/shaft-bearings/): available component families; shaft, support, loading and alignment remain unresolved.
- [Hannay SCR700](https://www.hannay.com/en-US/series/scr700/): industrial rewind reference, not a compatible spool selection. Manufacturer advises consultation for constant-tension applications. Independent collection limits remain a design requirement.
- [Greenlee G1](https://www.greenlee.com/us/en/g1-versi-tugger): commercial architecture benchmark for drill-driven pulling and quick line removal; do not transfer its ratings to PhiPull or data cable.
- [Mark-10 Series 7](https://mark-10.com/products/force-gauges/series-7/): M7-50 was listed at USD 1,900. Internal sampling up to 14 kHz and streaming are different; actual peak capture, calibrated range, storage duration and compatible fixture require review. This is a price example, not an instrument specification or selection.

Other prices are unknown, not zero. No quotes requested or purchases made.

## Mechanical prototype planning allowances (USD)

| Category | Low | High |
|---|---:|---:|
| Drive interface | 25 | 80 |
| Limiter | 75 | 250 |
| Capstan | 40 | 150 |
| Independent collection | 35 | 120 |
| Shafts and bearings | 35 | 100 |
| Frame and guarding | 80 | 250 |
| Guides and hardware | 25 | 75 |
| **Total** | **315** | **1,025** |

These are author-chosen placeholders for budgeting, not verified market prices or quotations. Exclude drill, tax, shipping, custom engineering/fabrication labor, lab fixtures/instruments, calibration, certification and contingency. A real prototype may cost materially more. Instrumentation should be a shared or borrowed laboratory resource if suitable and available, rather than embedded in each eventual product.

## Supplier inquiry checklist

Request current quote and lead time; dimensional drawings and mass; torque/speed/load/duty data; retention and alignment requirements; temperature and wear behavior; calibration and repeatability data; service parts and failure modes. Require exact SKU, datasheet revision, reviewed compatibility and traceable evidence before changing selection status. Do not order based on the static CAD study.

## Reproducible budget

`python -m model.budget` reads the research catalog. The catalog preserves missing prices and keeps published examples separate from assumed allowances. CI exercises totals, unknown values and the research-only status. Physical validation and qualified mechanical review remain required.
