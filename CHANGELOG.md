# Changelog

## Unreleased

The first draft of contract 1.0.0.

- The bundle: regions, sites, locations, operators, devices, device groups, interfaces,
  circuits, links, observations and tombstones, with keys, owners, units and rules.
- Registrations, and an audience for a bundle written for one consumer (D-01, ADR-037 in
  vakr).
- An interface observation sends the capacity of each direction, and where it came from
  (D-06).
- A tombstone's reason may be `deleted`, for a record deleted as a mistake.
- The interface-name rule, with test vectors (D-08).
- A rate has at most two decimals, checked by the checker as the number is written (D-18).
  `multipleOf` in the schema refused one valid rate in nine, such as 4.35.
- Examples that must pass and examples that must fail.
- The checker, the generated dictionary, crosswalk and diagram, and the change rule.
