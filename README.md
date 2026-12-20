# netops-contract

A shared format for network operations records, so that tools that each run alone can also
work together. An inventory, a monitor and a network map can agree on what a device, a
site, an interface or a circuit is, and pass those records as files.

It was written for [hirdir](https://github.com/robert-patrick-texas/hirdir) (inventory),
[vakr](https://github.com/robert-patrick-texas/vakr) (monitoring) and
[sunstone](https://github.com/robert-patrick-texas/sunstone) (network maps), and is open to
karvi (device automation) and lldp-runner (neighbor discovery).

**Status: a draft.** Version 1.3.0 is not accepted yet ([decisions](docs/DECISIONS.md), D-15).

## How it works

One tool writes a **bundle**: one JSON document with its records and what it knows about
them. Another reads it. Neither needs the other to be running.

```json
{
  "contract": "netops/exchange/1",
  "contract_version": "1.0.0",
  "producer": {"system": "hirdir", "version": "0.9.20"},
  "generated_at": "2026-12-11T16:05:00Z",
  "mode": "full",
  "audience": "vakr",
  "sites": [{"id": "…", "hid": "…", "code": "exa", "name": "Example Alpha"}],
  "devices": [{"id": "…", "hid": "…", "name": "exa-rtr-01", "site_id": "…"}]
}
```

- **Keys.** Every record has its producer's own `id`. It has hirdir's `hid` when the
  producer knows it, and an `origin` when the record is a copy of another system's. Names
  and addresses are never keys.
- **Times** are UTC, ending in `Z`.
- **Missing means "not said".** It never means zero, down or deleted. A tombstone ends a
  record.
- **What a tool sees** is kept apart from what is on record, and never overwrites it.

## Use it in a project

1. Copy `contract/`, `tools/contract.py` and `LICENSE.md` from a released tag into
   `contract/netops/`.
   Never fetch them at build time, so a release here cannot break your build.
2. Write bundles, and check them as a producer:
   `uv run contract/netops/tools/contract.py validate --strict bundle.json`.
3. Read every example in `contract/examples/valid/` in your tests, and run your own
   interface-name code against the vectors in `contract/interface-names.json`.
4. As a reader, ignore fields you don't know.

## A device list for other tools

`uv run contract/netops/tools/contract.py devices bundle.json > devices.csv` writes one CSV
row for each device that a tool can connect to: `id`, `hid`, `name`, `fqdn`,
`management_address`, `network`, `site`, `os_family`, `vendor`, `pid`, `model_name` and
`admin_state`. It leaves out a device that is a draft or retired, removed from the bundle's
audience, or without a management address, and names each one on stderr. A tool that reads
a list of devices, such as karvi's inventory, then needs no reader of its own.

## Read more

- [Dictionary](docs/dictionary.md): every shared field, and a lookup of each project's
  current fields.
- [Crosswalk](docs/crosswalk.md): where each concept lives in each project today.
- [Diagram](docs/diagram/er.svg): the entities and how they relate.
- [Decisions](docs/DECISIONS.md) and [roadmap](docs/ROADMAP.md).

## Work on it

`make check` runs every check. `make docs` rewrites the generated files. The rules are in
[AGENTS.md](AGENTS.md).

## License

[MIT](LICENSE.md).
