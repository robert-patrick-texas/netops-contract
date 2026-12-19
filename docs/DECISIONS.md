# Decisions

What was decided about sharing data between hirdir, vakr, sunstone, karvi and lldp-runner,
when, and why. The IDs come from the data-sharing review of 2026-12-11, which is kept
outside this repository. A decision that a project has written into its own record names
that record.

## Decided

| ID | Decision | Date | Why, and where it is recorded |
|---|---|---|---|
| D-01 | **A versioned exchange contract, with an adapter in each project.** A producer writes a bundle, and a consumer reads it. No project reads another's API for its inventory. The names of the 2026-11-26 design (hirdir's P-329 to P-341) are the canonical names. | 2026-12-12 | A consumer depends on the format, not on the version of another project's API, and can take a bundle from another producer later. vakr: ADR-037, "A bundle, not hirdir's API" |
| D-02 | **Keys: the producer's own `id` always, `hid` when known, `origin` on a copy.** hirdir's HID stays the preferred key across projects. Every reference in a bundle uses the producer's ids. | 2026-12-12 | Projects can share records without hirdir, and one that starts alone can join later. A copy is never sent back as new. vakr stores `hid` and sends its own `id` beside it: ADR-037, decision 1 |
| D-03 | **A device is the managed node, and its hardware may change.** The new record lists the old HIDs in `replaces`, and a tombstone says `replaced`. hirdir moves the registrations that follow the node (its P-332). hirdir does not mint a separate key for the node for now. | 2026-12-12 | hirdir makes a new item, with a new HID, for a replacement. A consumer that keyed its state by the old HID carries it over |
| D-04 | **The contract lives in its own public repository: this one.** | 2026-12-12 | A change to it does not wait for hirdir's release branches. Publishing it on GitHub is a separate step (see Open) |
| D-05 | **Storage takes the canonical names where a rename is cheap now; elsewhere the adapter maps.** vakr renames before its production install, with no old names kept (its ADR-037, part 1). sunstone renames with one release of old names (its SI-02 and SI-03). hirdir renames with no alias (its P-340). | 2026-12-12 | Renames cost little before production and more after it |
| D-06 | **Utilization is measured against the circuit's rate, not the port's speed, in each direction.** An interface observation sends the capacity of each direction and where it came from (`circuit`, `override`, `port`). A circuit whose two rates differ must say which side the device is on (replaced by D-19). | 2026-12-12 | A full 100 Mb/s circuit on a 1 Gb/s port is full. The review recommended the port's speed; the Architect chose the circuit's rate. vakr: ADR-037, decision 3 |
| D-07 | **A person confirms every first match.** When two projects join, the consumer proposes matches by host name, FQDN, address and site code; one that is not unique is named, and not proposed. The result is stored as `hid` or `external_ids`, and never worked out again. | 2026-12-12 | A wrong match joins two histories that cannot be taken apart. vakr: ADR-037, decision 4 |
| D-08 | **One rule for interface names, hirdir's P-331, in `contract/interface-names.json`.** The proposed forms (`Et`, the `HundredGigabitEthernet` long form and others) are used only after a check against names from real devices. | 2026-12-12 | vakr's simulator data holds none of these names, so the check needs a walk of a device that has them |
| D-09 | **Machines read vakr through its integration reader, never through a kiosk token.** | 2026-12-12 | A kiosk token has the operator role and reads everything. vakr: ADR-037, decision 5 |
| D-12 | **A sunstone link's id is made of each end's device key and port.** The device key is the `hid` where there is one, else the name. The port is in the one form for comparing (D-08). | 2026-12-12 | The id was made of both ends' names, so a rename changed it and dropped what was saved about the link. sunstone: its SI-01, and its saved state moves when a device gets a new `hid` (D-03) |
| D-13 | **A shared site has a code, and codes are unique without case.** hirdir shares only sites that have one. vakr stops filling a blank code with the site's name. | 2026-12-12 | The code is the fallback match key when no HID is known. vakr: ADR-037, decision 2 |
| D-14 | **This repository is under the MIT License.** | 2026-12-12 | Every project copies these files: hirdir, vakr and sunstone (Apache-2.0), karvi (MIT) and lldp-runner (public domain). MIT puts the fewest terms on a copy. A copy keeps `LICENSE.md` |
| D-16 | **The format carries four more things that sunstone's topology needs, all optional.** Carrier networks (`carrier_networks`, named by a side's `carrier_network_id`); several devices on a side of a circuit (`other_devices`, beside `device_id`); a model's `kind` and `type`; and the units of a stack (`members` of a device group). | 2026-12-12 | hirdir holds all four, and sunstone's SI-03, SI-04, SI-06 and SI-09 use them. A circuit into a carrier network had `z: null` before, so which network it was got lost. They are added while the contract is a draft, before hirdir builds its export |
| D-18 | **A rate's two decimals are the checker's to hold, and not the schema's.** `Mbps` has no `multipleOf`; `contract.py` refuses a third decimal, as the number is written. | 2026-12-12 | A schema library works out `multipleOf: 0.01` in binary floating point and refused 11,426 of the 100,000 rates from 0.01 to 1,000, 4.35 and 0.29 among them. One such circuit failed a whole bundle. Found by the review of hirdir 0.9.20, which writes the first bundles |
| D-19 | **A circuit's rates have no side.** `down_mbps` is the rate into the interface a circuit lands on, what it receives. `up_mbps` is the rate out of it, what it sends. The same holds at every end. A blank rate is the port's speed, `port_mbps`, so a circuit runs at its port speed both ways unless a rate is set: a 1 Gb/s port with `up_mbps` 40 receives at 1 Gb/s and sends at 40 Mb/s. `CircuitEnd`'s A and Z, and `CircuitCarrier.side` (P-338), stay: they say where a circuit lands and whose ID it is. This replaces the last sentence of D-06. | 2026-12-16 | The Architect: a rate is what an end receives or sends, and a circuit runs at its port speed both ways unless a rate is set. A rate toward the A side made a consumer find which end an interface is on, and turn the rates for a Z end. vakr reads the rates as given from its next release; hirdir changes its words in its next release |
| D-20 | **A device's state gains `ping`, and a tool reports its own state.** `Device.admin_state` (owner hirdir) takes `ping`: ICMP goes on, and SNMP polling stops. `DeviceObservation.own_admin_state` (owner vakr, optional) is the state that the observing tool holds for the device, one of `enabled`, `maintenance`, `ping`, `disabled` and `retired`. A person in vakr sets it, whatever the device's source. It never changes hirdir's record: hirdir shows it beside its own intent. Contract 1.1.0. | 2026-12-17 | The Architect: "Prefer to manage state in vakr as a runtime status, sticky across service restarts and reboots, and consider allowing hirdir as a second method to change state on devices it shares with vakr" and "consider hirdir being aware of all vakr state options." vakr keeps two layers, its own and the source's. hirdir sets `ping` through its layer, and reads vakr's own layer in vakr's report. The name is vakr's stored one, as D-05 asks; in an observation, "own" is the observing tool's. hirdir 0.9.26 and earlier refuse a report file with a column they don't know, and 0.9.27 takes it. So vakr sends the field only when hirdir's bundle says 1.1.0 or later. vakr: its ADR-040 and Appendix E.45 |
| D-21 | **The catalog comes in the bundle.** This settles D-17. Two optional lists: `vendors` (`name`, `aliases`, `enterprise_number`) and `catalog_entries` (`vendor_id`, `pid`, `pid_aliases`, `model_name`, `kind`, `type`, `function`, `sys_object_ids`). A device names its entry by `catalog_entry_hid`. The checker holds hirdir's rules of P-337: an enterprise number on one vendor at most; a sysObjectID on one entry at most, beneath its vendor's number where the vendor has one; and a PID or an alias once within a vendor, without regard to case. hirdir writes every vendor and model in use, also in a bundle for one audience, because a device may be seen as a model that its record does not name. A reader that takes no catalog passes both lists over. Contract 1.2.0. | 2026-12-17 | The Architect, on vakr's ADR-038: the catalog comes in the bundle, not from hirdir's API, and vakr keeps its copy in its own database, as every other record from hirdir, so its standby node copies it. One way in for every record, and one file that a tool reads. vakr reads it in its ADR-038 phase 1b, once hirdir writes it; a vakr before that passes the lists over. vakr: its ADR-038 and Appendix E.46 |

Also decided, and recorded where it applies:

- **A bundle for one consumer holds only the records registered with it,** the removed
  ones included, each with its registration's status (the Architect, 2026-12-12; vakr's
  ADR-037, decision 4). The contract carries this as `audience` and `registrations`.
- **Three readings of D-16** (the Architect confirmed them, 2026-12-12):
  - A unit of a stack is not a device. The stack is the device. A cluster managed as its
    members has no units here: each member is a device, and names the cluster in `group_id`.
  - A hirdir group on a side of a circuit that is not one device, such as a pair of
    routers, is sent as its members: one in `device_id`, the rest in `other_devices`.
  - What a tool sees of a unit, such as which switch is master now, is an observation. It
    has no place in the format yet, and comes with vakr's ADR-038.
- **vakr ignores locations** and rolls devices up to sites (the Architect, 2026-12-12). A
  bundle still carries locations for consumers that use them.

## Open

| ID | Question | Recommendation |
|---|---|---|
| D-10 | Who holds a device's operating system family? karvi needs it to choose commands, and no inventory has it. `Device.os_family` waits for an owner. | hirdir's catalog, as a fact of the model |
| D-11 | Full bundles, or a change feed? | Full bundles with tombstones, until hirdir's change feed (its P-223, after 1.0.0) |
| D-15 | When is contract 1.0.x accepted? Until then it is a draft, and any change is free. | When hirdir's exporter and vakr's importer both pass the shared examples |

## Proposed

Nothing yet.
