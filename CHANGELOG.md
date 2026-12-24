# Changelog

## 1.4.1 (2026-12-24)

A fix of `contract.py devices`. No field changes. It is still a draft of contract 1.0, not
accepted yet (D-15).

- `contract.py devices` gives no platform to a device that has none and names no model. Where
  a catalog entry's `hid` was null, such a device took that entry's platform.
- The crosswalk gives sunstone's fields for a device's model and platform.

## 1.4.0 (2026-12-20)

A draft fix of 1.3.0. It is still a draft of contract 1.0, not accepted yet (D-15).

- The operating system family is named `platform`, as NetBox, Nautobot, Nornir and karvi
  name it: `CatalogEntry.platform` and `Device.platform`, where 1.3.0 had `os_family`
  (D-10, version 1.4.0). A device's platform is its own where it has one, else its model's,
  so a model that runs two platforms holds the usual one or none. A draft fix: nothing read
  `os_family`. The example of 1.3.0 is renamed `13-hirdir-platform.json`, with such a model.
- `contract.py devices` writes the column `platform`, where it wrote `os_family`.
- The invalid example `unknown-field.json` sends `model`, where it sent `platform`, which is
  a field now.

## 1.3.0 (2026-12-20)

The first release. It is a draft of contract 1.0, not accepted yet (D-15).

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
- A circuit's rates have no side (D-19, version 1.0.1). `down_mbps` is what the interface at
  each end receives, and `up_mbps` what it sends. A blank rate is the port's speed.
- A device's `admin_state` may be `ping`: ICMP goes on, and SNMP polling stops. A device
  observation may carry `own_admin_state`, the state that the observing tool holds for the
  device, with five values, so that hirdir can show vakr's state (D-20, version 1.1.0).
- hirdir's catalog may come in a bundle: `vendors`, with their aliases and enterprise numbers,
  and `catalog_entries`, with the other spellings of each PID and its SNMP identifiers, so
  that a tool recognizes a model (D-21, version 1.2.0). The checker holds the catalog's rules,
  with five examples that must fail. A reader that takes no catalog passes it over.
- A catalog entry may give its model's operating system family, `os_family`, in karvi's
  built-in names. A device carries its model's family. hirdir owns both (D-10, version 1.3.0).
- `contract.py devices` writes a bundle's devices as CSV, one row for each device that a tool
  can connect to, and names each device it leaves out (D-24).
- Examples that must pass and examples that must fail.
- The checker, the generated dictionary, crosswalk and diagram, and the change rule.
