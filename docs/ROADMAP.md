# Roadmap

What is next for the contract, and what each project does with it. The order follows the
decisions in [DECISIONS.md](DECISIONS.md). Each project's own tasks are tracked in that
project.

## Next

- [ ] Accept contract 1.0.x (D-15), when hirdir's exporter and vakr's importer both pass the
      shared examples.

## Not done yet

- [ ] **vakr writes interfaces and observations**, through its integration reader (API-003).
- [ ] **sunstone reads bundles**: places, devices and circuits from hirdir (SI-09), and
      interface state from vakr (SI-08), with ports matched by `name_key`.
- [ ] **The interface-name table checked** against walks of real devices that have `Hu`,
      `Twe`, `Fo` and `Et` ports (D-08).
- [ ] **lldp-runner writes neighbor observations** for sunstone's discovery.
- [ ] **hirdir writes each model's platform** and each item's own, on each catalog entry and
      each device (D-10, contract 1.4.0).
- [ ] **karvi's inventory from a bundle**, as CSV, once hirdir writes the platform (D-10).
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
- [x] **hirdir writes a bundle** (0.9.20): `hirdir export --format netops`, and one for
      each audience. Its output passes `validate --strict` in hirdir's checks.
- [x] **vakr reads it** (ADR-037, part 2, vakr 0.9.0): the pull, the first match, and the
      report back.
- [x] **hirdir writes the catalog** in every bundle (D-21, hirdir 0.9.28), and vakr reads it
      (ADR-038 phase 1b, vakr 0.14.0).
