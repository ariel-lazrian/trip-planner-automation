from datetime import date


def format_date_range(start_date: str, end_date: str) -> str:
    start = date.fromisoformat(start_date)
    end = date.fromisoformat(end_date)
    return (
        f"{start.strftime('%b')} {start.day}, {start.year} — "
        f"{end.strftime('%b')} {end.day}, {end.year}"
    )


def calculate_trip_duration(start_date: str, end_date: str) -> int:
    start = date.fromisoformat(start_date)
    end = date.fromisoformat(end_date)
    return (end - start).days + 1
