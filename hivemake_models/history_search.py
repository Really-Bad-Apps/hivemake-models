"""Explicit published-history search; no generated answers or provider identifiers."""
from dataclasses import dataclass, field
from uuid import UUID


@dataclass(frozen=True)
class HistoryMatch:
    source_kind: str
    source_id: UUID
    hive_id: UUID
    source_epoch: int
    snippet: str
    rank: int
    historical: bool = True
    source_link: str | None = None


@dataclass(frozen=True)
class HistorySearchResult:
    status: str
    matches: list[HistoryMatch] = field(default_factory=list)
    reason: str | None = None
    coverage: str | None = None
    indexed_at: int | None = None


def validate_history_query(query: str, limit: int) -> None:
    if not isinstance(query, str) or not query.strip() or len(query) > 2000:
        raise ValueError('query must contain 1..2000 nonblank characters')
    if type(limit) is not int or not 1 <= limit <= 10:
        raise ValueError('limit must be an integer from 1 to 10')


def history_result_from_payload(payload: dict) -> HistorySearchResult:
    """Parse the additive wire contract; unavailable is distinct from ready-empty."""
    if payload.get('status') not in ('ready', 'unavailable'):
        raise ValueError('invalid history search status')
    matches = [HistoryMatch(**(row | {'source_id': UUID(row['source_id']),
                                    'hive_id': UUID(row['hive_id'])}))
               for row in payload.get('matches', [])]
    if len(matches) > 10 or (payload['status'] == 'unavailable' and matches):
        raise ValueError('invalid history search matches')
    return HistorySearchResult(payload['status'], matches, payload.get('reason'),
                               payload.get('coverage'), payload.get('indexed_at'))
