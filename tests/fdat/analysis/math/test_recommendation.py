import pytest

from fdat.analysis.math.recommendation import get_analyst_consensus_score


@pytest.mark.parametrize(
    "strong_buy,buy,hold,sell,strong_sell,expected",
    [
        (10, 0, 0, 0, 0, 5.0),
        (0, 10, 0, 0, 0, 4.0),
        (0, 0, 10, 0, 0, 3.0),
        (0, 0, 0, 10, 0, 2.0),
        (0, 0, 0, 0, 10, 1.0),
        (1, 1, 1, 1, 1, 3.0),
        (2, 3, 4, 1, 0, 3.6),
        (0, 0, 0, 0, 0, 0.0),
    ],
)
def test_get_analyst_consensus_score(
    strong_buy, buy, hold, sell, strong_sell, expected
):
    assert (
        get_analyst_consensus_score(
            strong_buy, buy, hold, sell, strong_sell
        )
        == expected
    )
