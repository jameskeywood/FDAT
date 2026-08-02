from datetime import datetime, UTC


def normalise_timestamp(timestamp: datetime | str | int) -> datetime:

    if isinstance(timestamp, str):
        timestamp = datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
    elif isinstance(timestamp, int):
        timestamp = datetime.fromtimestamp(timestamp, tz=UTC)

    if timestamp.tzinfo is None:
        return timestamp.replace(tzinfo=UTC)

    return timestamp.astimezone(UTC)


def filter_timestamp(timestamp: datetime,
                     start_time: datetime,
                     end_time: datetime) -> bool:

        if timestamp < start_time:
            return True
        
        if timestamp > end_time:
            return True

        return False
