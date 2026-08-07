from datetime import date

import pytest

from copilot import filter_active_users, get_cutoff_date


class TestGetCutoffDate:
    def test_regular_date(self):
        assert get_cutoff_date(date(2026, 8, 7), years=5) == date(2021, 8, 7)

    def test_leap_day_falls_back_to_feb_28(self):
        # 2024 is a leap year, 2019 is not, so Feb 29 has no direct equivalent.
        assert get_cutoff_date(date(2024, 2, 29), years=5) == date(2019, 2, 28)

    def test_leap_day_to_leap_year_keeps_feb_29(self):
        assert get_cutoff_date(date(2024, 2, 29), years=4) == date(2020, 2, 29)

    def test_default_years_is_five(self):
        assert get_cutoff_date(date(2026, 8, 7)) == date(2021, 8, 7)


class TestFilterActiveUsers:
    @pytest.fixture
    def users(self):
        return [
            {"name": "Ana", "last_login": "2018-03-15"},
            {"name": "Bob", "last_login": "2024-01-10"},
            {"name": "Alex", "last_login": "2019-07-22"},
            {"name": "Maria", "last_login": "2025-02-01"},
        ]

    def test_filters_out_users_before_cutoff(self, users):
        cutoff_date = date(2021, 8, 7)
        result = filter_active_users(users, cutoff_date)
        assert [user["name"] for user in result] == ["Bob", "Maria"]

    def test_user_exactly_on_cutoff_is_kept(self, users):
        cutoff_date = date(2018, 3, 15)
        result = filter_active_users(users, cutoff_date)
        assert result[0]["name"] == "Ana"

    def test_empty_user_list_returns_empty(self):
        assert filter_active_users([], date(2021, 8, 7)) == []

    def test_all_users_inactive(self, users):
        cutoff_date = date(2026, 1, 1)
        assert filter_active_users(users, cutoff_date) == []

    def test_all_users_active(self, users):
        cutoff_date = date(2000, 1, 1)
        result = filter_active_users(users, cutoff_date)
        assert len(result) == len(users)
