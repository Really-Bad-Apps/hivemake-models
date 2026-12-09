"""Read-only owner fleet inventory; timestamps are server Unix seconds."""

from dataclasses import dataclass, field
from uuid import UUID


@dataclass(frozen=True)
class RunningBuild:
    source_sha: str
    build_id: str | None = None
    release_sequence: int | None = None
    platform: str | None = None
    channel: str | None = None


@dataclass(frozen=True)
class RunnerInventoryEntry:
    id: UUID
    display_name: str
    last_seen_at: int
    online: bool
    running_build: RunningBuild | None = None


@dataclass(frozen=True)
class RunnerInventory:
    runners: list[RunnerInventoryEntry] = field(default_factory=list)
