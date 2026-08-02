from datetime import UTC, datetime

import pytest

from fdat.util.time.timestamp import filter_timestamp, normalise_timestamp


@pytest.mark.parametrize(
    "value, expected",
    [
        (
            datetime(2024, 1, 1, 12, 0),
            datetime(2024, 1, 1, 12, 0, tzinfo=UTC),
        ),
        (
            datetime(2024, 1, 1, 12, 0, tzinfo=UTC),
            datetime(2024, 1, 1, 12, 0, tzinfo=UTC),
        ),
        (
            "2024-01-01T12:00:00Z",
            datetime(2024, 1, 1, 12, 0, tzinfo=UTC),
        ),
        (
            1704110400,
            datetime(2024, 1, 1, 12, 0, tzinfo=UTC),
        ),
    ],
)
def test_normalise_timestamp(value, expected):
    assert normalise_timestamp(value) == expected


@pytest.mark.parametrize(
    "timestamp, expected",
    [
        (datetime(2024, 1, 1, 9, 59, tzinfo=UTC), True),
        (datetime(2024, 1, 1, 10, 0, tzinfo=UTC), False),
        (datetime(2024, 1, 1, 11, 0, tzinfo=UTC), False),
        (datetime(2024, 1, 1, 12, 0, tzinfo=UTC), False),
        (datetime(2024, 1, 1, 12, 1, tzinfo=UTC), True),
    ],
)
def test_filter_timestamp(timestamp, expected):
    start = datetime(2024, 1, 1, 10, 0, tzinfo=UTC)
    end = datetime(2024, 1, 1, 12, 0, tzinfo=UTC)

    assert filter_timestamp(timestamp, start, end) is expected
