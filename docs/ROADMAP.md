# Roadmap

What is next for the contract, and what each project does with it. The order follows the
decisions in [DECISIONS.md](DECISIONS.md). Each project's own tasks are tracked in that
project.

## Next

- [ ] Accept contract 1.0.0 (D-15), when hirdir's exporter and vakr's importer both pass the
      shared examples.

## Not done yet

- [ ] **hirdir writes a bundle** (with 0.9.20): `hirdir export --format netops`, and one for
      each audience. It needs the interface of a circuit's device (P-330), the handover
      of a registration on a replacement (P-332), a site's time zone (P-339) and the box
      (P-341). Its output passes `validate --strict` in hirdir's checks.
- [ ] **vakr reads it** (ADR-037, part 2, after hirdir 0.9.20): the pull, the first match, and
      the report back.
- [ ] **vakr writes interfaces and observations**, through its integration reader (API-003).
- [ ] **sunstone reads bundles**: places, devices and circuits from hirdir (SI-09), and
      interface state from vakr (SI-08), with ports matched by `name_key`.
- [ ] **The interface-name table checked** against walks of real devices that have `Hu`,
      `Twe`, `Fo` and `Et` ports (D-08).
- [ ] **lldp-runner writes neighbor observations** for sunstone's discovery.
- [ ] **The catalog**: in a bundle, or from hirdir's API (D-17), with vakr's ADR-038. What a
      tool sees of a stack's units comes with it.
- [ ] **karvi's inventory from a bundle**, as CSV, once D-10 is decided.
- [ ] **Change bundles** from hirdir's audit trail (D-11).

## Done

- [x] The contract's first draft, its examples, the interface-name vectors, the checker,
      the dictionary, the crosswalk and the diagram (the data-sharing review, 2026-12-11).
- [x] This repository published on GitHub (2026-12-12).
- [x] `contract.py diff` compares the bundle itself, and the wording of shared types and
      rules, by the same rules as every field.
- [x] sunstone's link ids settled (D-12): each end's device key and port.
- [x] What sunstone's topology needs (D-16): carrier networks, several devices on a side of a
      circuit, a model's kind and type, and the units of a stack.
- [x] The decisions of 2026-12-12 carried into hirdir (its Integrations page, P-346, and
      the amended P-329, P-331, P-332 and P-341) and into sunstone (its SI-01, SI-02, SI-03,
      SI-05, SI-08 and SI-09).
- [x] The changes the decisions of 2026-12-12 ask for: registrations and an audience, the
      capacity of each direction, and the `deleted` reason on a tombstone.
