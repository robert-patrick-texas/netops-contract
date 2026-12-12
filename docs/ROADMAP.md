# Roadmap

What is next for the contract, and what each project does with it. The order follows the
decisions in [DECISIONS.md](DECISIONS.md). Each project's own tasks are tracked in that
project.

## Next

- [ ] Publish this repository on GitHub, at the Architect's word.
- [ ] Carry the decisions of 2026-12-12 into hirdir: its Integrations page says vakr and
      sunstone read hirdir's API, and now they read a bundle; a bundle export joins the
      0.9.20 plan.
- [ ] Carry them into sunstone: SI-01, SI-02, SI-03, SI-05, SI-08 and SI-09 read bundles,
      and D-12 settles link ids before SI-01.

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
- [ ] **karvi's inventory from a bundle**, as CSV, once D-10 is decided.
- [ ] **Change bundles** from hirdir's audit trail (D-11).
- [ ] Contract 1.0.0 accepted (D-15).

## Done

- [x] The contract's first draft, its examples, the interface-name vectors, the checker,
      the dictionary, the crosswalk and the diagram (the data-sharing review, 2026-12-11).
- [x] The changes the decisions of 2026-12-12 ask for: registrations and an audience, the
      capacity of each direction, and the `deleted` reason on a tombstone.
