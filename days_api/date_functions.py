"""Functions for working with dates."""
from datetime import datetime, date


def convert_to_datetime(date_val: str) -> datetime:
    """Converts a string date to a datetime format."""
    try:
        return datetime.strptime(date_val, "%d.%m.%Y")
    except (TypeError, ValueError):
        raise ValueError("Unable to convert value to datetime.") from None


def get_days_between(first: datetime, last: datetime) -> int:
    """Returns the difference of days between first and last"""
    if not isinstance(first, datetime) or not isinstance(last, datetime):
        raise TypeError("Datetimes required.")
    days_between = (last - first).days
    return days_between


def get_day_of_week_on(date_val: datetime) -> str:
    """Finds the day of the week for the provided date."""
    if not isinstance(date_val, datetime):
        raise TypeError("Datetime required.")
    day_of_week = date_val.strftime("%A")
    return day_of_week


def get_current_age(birthdate: date) -> int:
    """Finds current age from a given birthdate"""
    if not isinstance(birthdate, date):
        raise TypeError("Date required.")
    today = date.today()
    current_age = today.year - birthdate.year - \
        ((today.month, today.day) < (birthdate.month, birthdate.day))
    return current_age
