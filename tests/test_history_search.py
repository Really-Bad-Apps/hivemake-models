import pytest
from hivemake_models.history_search import (
    history_result_from_payload,
    validate_history_query,
)


@pytest.mark.parametrize('query,limit', [('', 5), ('  ', 5), ('x'*2001, 5), ('x', 0), ('x', 11), ('x', True)])
def test_invalid_request(query, limit):
    with pytest.raises(ValueError):
        validate_history_query(query, limit)


def test_ready_empty_distinct_from_unavailable():
    assert history_result_from_payload({'status':'ready','matches':[]}).status == 'ready'
    assert history_result_from_payload({'status':'unavailable','reason':'history_not_ready'}).reason == 'history_not_ready'
