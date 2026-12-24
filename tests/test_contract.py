"""Tests of the contract's change rule, and of what a consumer tolerates.

`make check` also runs `tools/contract.py check`, which covers the schema, the examples,
the interface-name vectors, the crosswalk and the generated files.
"""

import argparse
import copy
import importlib.util
import json
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("contract", ROOT / "tools" / "contract.py")
assert _spec is not None and _spec.loader is not None
contract = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(contract)

BASE = contract.load(contract.SCHEMA)
_MAJOR, _MINOR, _PATCH = (int(n) for n in BASE["x-version"].split("."))
# A patch step and a minor step from the current version, so that a version step breaks no test.
PATCH, MINOR = f"{_MAJOR}.{_MINOR}.{_PATCH + 1}", f"{_MAJOR}.{_MINOR + 1}.0"


def run_diff(tmp_path: Path, new: dict) -> int:
    """Write the current schema and a changed one, and return the diff's exit code."""
    old_path, new_path = tmp_path / "old.json", tmp_path / "new.json"
    old_path.write_text(json.dumps(BASE))
    new_path.write_text(json.dumps(new))
    return contract.cmd_diff(argparse.Namespace(old=str(old_path), new=str(new_path)))


def test_check_passes() -> None:
    """The contract, its examples and its generated files agree."""
    assert contract.cmd_check(argparse.Namespace()) == 0


def test_an_optional_field_is_a_minor_step(tmp_path: Path) -> None:
    """Adding an optional field passes with a minor step, and not with a patch."""
    new = copy.deepcopy(BASE)
    new["$defs"]["Interface"]["properties"]["lag_id"] = {"type": ["string", "null"], "description": "x"}
    new["x-version"] = MINOR
    assert run_diff(tmp_path, new) == 0
    new["x-version"] = PATCH
    assert run_diff(tmp_path, new) == 1


def test_a_new_optional_list_in_the_bundle_is_a_minor_step(tmp_path: Path) -> None:
    """A new list at the top of a bundle passes with a minor step, and not with a patch."""
    new = copy.deepcopy(BASE)
    new["properties"]["racks"] = {"type": "array", "items": {"$ref": "#/$defs/Location"}}
    new["x-version"] = MINOR
    assert run_diff(tmp_path, new) == 0
    new["x-version"] = PATCH
    assert run_diff(tmp_path, new) == 1


@pytest.mark.parametrize("change", ["remove", "retype", "require"])
def test_a_narrower_bundle_needs_a_major_step(tmp_path: Path, change: str) -> None:
    """A list that is removed, changed or made required is refused with a minor step."""
    new = copy.deepcopy(BASE)
    if change == "remove":
        del new["properties"]["links"]
    elif change == "retype":
        new["properties"]["links"] = {"type": "object"}
    else:
        new["required"].append("links")
    new["x-version"] = MINOR
    assert run_diff(tmp_path, new) == 1
    new["x-version"], new["$id"] = "2.0.0", "netops/exchange/2"
    assert run_diff(tmp_path, new) == 0


def test_a_rename_needs_a_major_step(tmp_path: Path) -> None:
    """A renamed field is refused with a minor step."""
    new = copy.deepcopy(BASE)
    site = new["$defs"]["Site"]["properties"]
    site["timezone"] = site.pop("time_zone")
    new["x-version"] = MINOR
    assert run_diff(tmp_path, new) == 1
    new["x-version"], new["$id"] = "2.0.0", "netops/exchange/2"
    assert run_diff(tmp_path, new) == 0


def test_a_change_of_meaning_needs_a_step(tmp_path: Path) -> None:
    """A reworded description is refused until the version moves."""
    new = copy.deepcopy(BASE)
    new["$defs"]["Circuit"]["properties"]["down_mbps"]["description"] = "A rate, worded another way."
    assert run_diff(tmp_path, new) == 1
    new["x-version"] = PATCH
    assert run_diff(tmp_path, new) == 0


@pytest.mark.parametrize("change", ["unit", "rule"])
def test_a_change_of_a_shared_meaning_needs_a_step(tmp_path: Path, change: str) -> None:
    """A reworded shared type, or a reworded rule of the bundle, is refused until the version moves."""
    new = copy.deepcopy(BASE)
    if change == "unit":
        new["$defs"]["Mbps"]["description"] = "A configured rate in bits per second."
    else:
        new["x-rules"]["missing"] = "A field left out is zero."
    assert run_diff(tmp_path, new) == 1
    new["x-version"] = PATCH
    assert run_diff(tmp_path, new) == 0


def test_a_new_value_of_a_shared_list_is_a_minor_step(tmp_path: Path) -> None:
    """A value added to a shared type's list passes with a minor step, and not with a patch."""
    new = copy.deepcopy(BASE)
    new["$defs"]["RecordStatus"]["enum"].append("archived")
    new["x-version"] = MINOR
    assert run_diff(tmp_path, new) == 0
    new["x-version"] = PATCH
    assert run_diff(tmp_path, new) == 1


def test_a_version_step_alone_is_no_change(tmp_path: Path) -> None:
    """The version and its status are not themselves a change of the contract."""
    new = copy.deepcopy(BASE)
    new["x-version"], new["x-status"] = PATCH, "accepted"
    assert contract.changes(BASE, new) == []


def test_a_consumer_ignores_a_field_it_does_not_know() -> None:
    """An unknown field fails a producer and not a consumer."""
    bundle = contract.load(contract.EXAMPLES / "valid" / "01-hirdir-alone.json")
    bundle["devices"][0]["from_a_newer_minor_version"] = 1
    assert contract.validate(bundle, strict=True)[0]
    assert contract.validate(bundle, strict=False)[0] == []


@pytest.mark.parametrize("name", ["Gi0/0/1", "GigabitEthernet0/0/1", " gi0/0/1 "])
def test_one_port_has_one_key(name: str) -> None:
    """Every spelling of a port compares the same."""
    table = contract.load(contract.NAMES)["types"]
    assert contract.interface_key(name, table) == "gigabitethernet0/0/1"


def with_rate(rate: float) -> dict:
    """Return the first example with a circuit's download rate set."""
    bundle = contract.load(contract.EXAMPLES / "valid" / "04-hirdir-after-join.json")
    bundle["circuits"][0]["down_mbps"] = rate
    return bundle


@pytest.mark.parametrize("rate", [0, 0.07, 0.29, 1.13, 1.54, 4.35, 8.2, 9.95, 100000.01, 1e3])
def test_a_rate_of_two_decimals_is_valid(rate: float) -> None:
    """A float is not a whole number of hundredths, so the decimals it is written with count."""
    assert contract.validate(with_rate(rate), strict=True)[0] == []


def test_every_rate_of_two_decimals_is_valid() -> None:
    """None of the rates from 0.01 to 1,000 is refused, as one in nine was."""
    circuits = [{"down_mbps": json.loads(f"{n / 100:.2f}")} for n in range(1, 100_001)]
    assert contract.check_rates({"circuits": circuits}) == []


@pytest.mark.parametrize("rate", [1.545, 0.001])
def test_a_rate_of_three_decimals_is_refused(rate: float) -> None:
    """In any record, at any depth, with the path of the field."""
    errors = contract.validate(with_rate(rate), strict=True)[0]
    assert errors == [f"rate: .circuits[0].down_mbps = {rate} has more than two decimals"]


def test_a_crosswalk_row_with_no_tag_has_no_empty_label(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """A row with no tag starts its mapping with the text, not an empty bold label."""
    data = contract.load(contract.CROSSWALK)
    data["rows"] = [{**data["rows"][0], "tags": []}]
    path = tmp_path / "crosswalk.json"
    path.write_text(json.dumps(data))
    monkeypatch.setattr(contract, "CROSSWALK", path)
    page = contract.gen_crosswalk(BASE)
    assert "**.**" not in page
    assert f"| {data['rows'][0]['mapping']} |" in page


EXAMPLE_13 = contract.EXAMPLES / "valid" / "13-hirdir-platform.json"


def column(rows: list[list[str]], name: str) -> list[str]:
    """Return one column of the device list's rows."""
    return [row[contract.DEVICE_COLUMNS.index(name)] for row in rows]


def by_name(rows: list[list[str]], name: str) -> dict[str, str]:
    """Return one column of the device list's rows, by each device's name."""
    return dict(zip(column(rows, "name"), column(rows, name), strict=True))


def test_the_device_list_holds_each_device_a_tool_can_reach() -> None:
    """Three switches with their address, site and platform; the device with no address is named."""
    rows, left = contract.device_rows(contract.load(EXAMPLE_13))
    assert column(rows, "name") == ["exa-leaf-01", "exa-sw-01", "exa-sw-02"]
    assert column(rows, "management_address") == ["192.0.2.32", "192.0.2.30", "192.0.2.31"]
    assert column(rows, "site") == ["exa", "exa", "exa"]
    assert column(rows, "platform") == ["cisco_nxos", "cisco_ios", "juniper_junos"]
    assert left == ["exa-pdu-01 (0193a8e2-6c1f-7a10-8b2c-3d4e5f001032): no management address"]


def test_the_platform_comes_from_the_catalog_entry() -> None:
    """A device that gives no platform takes its model's (D-10)."""
    bundle = contract.load(EXAMPLE_13)
    del bundle["devices"][0]["platform"]
    assert by_name(contract.device_rows(bundle)[0], "platform")["exa-sw-01"] == "cisco_ios"


def test_a_device_with_no_model_takes_no_platform() -> None:
    """A catalog entry whose hid is null is no device's model, so it gives no platform."""
    bundle = contract.load(EXAMPLE_13)
    device, entry = bundle["devices"][0], bundle["catalog_entries"][0]
    device["platform"] = device["catalog_entry_hid"] = entry["hid"] = None
    assert by_name(contract.device_rows(bundle)[0], "platform")["exa-sw-01"] == ""


def test_the_primary_address_goes_first() -> None:
    """The primary address, wherever it is listed; with none primary, the first."""
    bundle = contract.load(EXAMPLE_13)
    bundle["devices"][0]["management_addresses"] = [
        {"address": "2001:db8::30", "primary": False},
        {"address": "192.0.2.30", "primary": True},
    ]
    assert by_name(contract.device_rows(bundle)[0], "management_address")["exa-sw-01"] == "192.0.2.30"
    bundle["devices"][0]["management_addresses"][1]["primary"] = False
    assert by_name(contract.device_rows(bundle)[0], "management_address")["exa-sw-01"] == "2001:db8::30"


def test_a_retired_or_removed_device_is_left_out() -> None:
    """A tool passes over a device that is retired, or that a person removed from it."""
    bundle = contract.load(EXAMPLE_13)
    bundle["audience"] = "karvi"
    bundle["devices"][0]["record_status"] = "retired"
    bundle["devices"][1]["registrations"] = [{"system": "karvi", "status": "removed"}]
    rows, left = contract.device_rows(bundle)
    assert column(rows, "name") == ["exa-leaf-01"]
    assert [line.split(": ")[1] for line in left] == [
        "no management address",
        "retired",
        "removed from karvi",
    ]


def test_the_device_list_command(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    """The command writes CSV under a header and names what it leaves out; a bad bundle gives no list."""
    assert contract.cmd_devices(argparse.Namespace(bundle=str(EXAMPLE_13))) == 0
    out, err = capsys.readouterr()
    assert out.splitlines()[0] == ",".join(contract.DEVICE_COLUMNS)
    assert len(out.splitlines()) == 4
    assert err.startswith("left out: exa-pdu-01 ")
    bad = tmp_path / "bad.json"
    bad.write_text(json.dumps({"contract": "netops/exchange/1"}))
    assert contract.cmd_devices(argparse.Namespace(bundle=str(bad))) == 1
    out, err = capsys.readouterr()
    assert out == ""
    assert err.startswith("error: ")
