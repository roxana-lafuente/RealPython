"""
This code filters out users who have not logged in for more than
5 years. It defines a list of users with their last login dates,
calculates a cutoff date that is 5 years before the current date,
and removes any users whose last login date is earlier than the
cutoff date. Finally, it prints the updated list of users.
"""
from datetime import datetime

users = [
    {"name": "Ana", "last_login": "2018-03-15"},
    {"name": "Bob", "last_login": "2024-01-10"},
    {"name": "Alex", "last_login": "2019-07-22"},
    {"name": "Maria", "last_login": "2025-02-01"},
]

cutoff_date = datetime.now().replace(year=datetime.now().year - 5)

for user in users:
    last_login = datetime.strptime(user["last_login"], "%Y-%m-%d")
    if last_login < cutoff_date:
        users.remove(user)
print(users)