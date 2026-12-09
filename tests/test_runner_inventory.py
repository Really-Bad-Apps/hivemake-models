from dataclasses import asdict
from uuid import uuid4
from hivemake_models import RunnerInventory, RunnerInventoryEntry, RunningBuild


def test_inventory_optional_legacy_build_and_unix_timestamp():
    row = RunnerInventoryEntry(uuid4(), 'host', 123, False)
    assert asdict(row)['running_build'] is None
    assert RunnerInventory().runners == []
    assert asdict(RunningBuild('a' * 40))['release_sequence'] is None
