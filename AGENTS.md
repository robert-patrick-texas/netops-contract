# netops-contract

The shared format that hirdir, vakr, sunstone, karvi and lldp-runner exchange network
operations records in: places, devices, interfaces, circuits, links and observations. Each
project keeps its own storage and runs alone; this repository holds only the format, its
examples, its checker, and a command that turns a bundle into a list of devices (D-24). No
project's code imports anything from here: each keeps a copy of a released version.

## Where things are

- `contract/netops-exchange.schema.json`: **the authoritative model**, a JSON Schema
  2020-12 file. Its `x-` keys hold owners, units, normalization rules, where each name
  belongs, and the relationships. Its version is `x-version`, the only place the version
  is written.
- `contract/interface-names.json`: the one rule for comparing interface names, and its
  test vectors.
- `contract/crosswalk.json`: each project's current field for each shared concept.
- `contract/examples/`: bundles that must pass, and bundles that must fail, each with an
  `.expect` file that names the error it must cause.
- `docs/dictionary.md`, `docs/crosswalk.md`, `docs/diagram/er.mmd`: **generated**. Never
  edit them. `docs/diagram/er.svg` is rendered from the source beside it.
- `docs/DECISIONS.md`: what was decided and why. `docs/ROADMAP.md`: what is next.
- `tools/contract.py`: the checker, the generators and the device list. It carries its own
  dependencies, so a copy runs in any project with `uv run`.

## Commands

- `make check`: what every change and CI run. The contract, its examples, the generated
  files, the tests, lint and types.
- `make docs`: rewrite the generated files after a change to the schema or the crosswalk.
- `make render`: draw `docs/diagram/er.svg` with mermaid-cli (`mmdc`). Where its browser
  sandbox cannot start, set `MMDC_PUPPETEER_CONFIG` to a file with
  `{"args": ["--no-sandbox"]}`.
- `uv run tools/contract.py diff OLD NEW`: the size of a change, and whether the version
  step covers it.
- `uv run tools/contract.py devices BUNDLE`: the bundle's devices as CSV, one row for each
  device that a tool can connect to (D-24).

## Rules

- **Change the schema, not the generated files.** Then run `make docs` and `make check`.
- **Versions.** Until 1.0.x is accepted (D-15), the contract is a draft. The draft steps its
  version too, as the diff asks (the Architect, 2026-12-16: 1.0.1). After acceptance: an
  optional field or a new enum value is a minor step; a removal, a rename, a new required
  field or a narrower rule is a major step, with a new `$id`. A change of wording is a
  patch step, and the diff marks it `semantic`: the Architect reviews whether the meaning
  changed. CI refuses a step that is too small.
- **Every shared field has a crosswalk row.** A project that renames a field updates its
  cell in `contract/crosswalk.json` in the same piece of work.
- **Synthetic data only**: `example.com`, `example.net`, `192.0.2.0/24`,
  `198.51.100.0/24`, `203.0.113.0/24` and `2001:db8::/32`. No real host, site or person.
- **No credential in the contract,** not even the name of one.
- **Missing is never zero, never down and never deleted.** Only a tombstone or
  `record_status: retired` ends a record.

## Releases

A release is a tag `vMAJOR.MINOR.PATCH` that matches `x-version`, at the Architect's word. Each
project then copies `contract/`, `tools/contract.py` and `LICENSE.md` into its
`contract/netops/`, when it chooses to move.
