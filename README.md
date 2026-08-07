# RealPython

RealPython Demo PR Agents for Exploring AI Coding Agent Workflows Video Course

## What this does

`copilot.py` filters a list of users down to those who have logged in
within the last 5 years, based on each user's `last_login` date.

- `get_cutoff_date(today, years=5)` computes the date 5 years before a
  given date (handling the Feb 29 leap-day edge case).
- `filter_active_users(users, cutoff_date)` returns only the users whose
  `last_login` is on or after the cutoff date.

## Requirements

- Python 3.10+

## Usage

Run the script directly to print the active users:

```bash
python3 copilot.py
```

## Testing

Install the test dependencies and run the test suite with `pytest`:

```bash
pip install -r requirements-dev.txt
pytest
```
