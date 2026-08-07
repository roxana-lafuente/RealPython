"""
This code filters out users who have not logged in for more than
5 years. It defines a list of users with their last login dates,
calculates a cutoff date that is 5 years before the current date,
and removes any users whose last login date is earlier than the
cutoff date. Finally, it prints the updated list of users.
"""
from datetime import date, datetime

INACTIVITY_YEARS = 5

USERS = [
    {"name": "Ana", "last_login": "2018-03-15"},
    {"name": "Bob", "last_login": "2024-01-10"},
    {"name": "Alex", "last_login": "2019-07-22"},
    {"name": "Maria", "last_login": "2025-02-01"},
]


def get_cutoff_date(today: date, years: int = INACTIVITY_YEARS) -> date:
    """Return the date exactly `years` before `today`."""
    try:
        return today.replace(year=today.year - years)
    except ValueError:
        # today is Feb 29 on a leap year and the target year has no Feb 29
        return today.replace(month=2, day=28, year=today.year - years)


def filter_active_users(users: list[dict], cutoff_date: date) -> list[dict]:
    """Return only the users whose last login is on or after `cutoff_date`."""
    return [
        user
        for user in users
        if datetime.strptime(user["last_login"], "%Y-%m-%d").date() >= cutoff_date
    ]


if __name__ == "__main__":
    cutoff_date = get_cutoff_date(datetime.now().date())
    active_users = filter_active_users(USERS, cutoff_date)
    print(active_users)
