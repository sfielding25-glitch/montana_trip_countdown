import unittest
from datetime import datetime

from app import get_time_remaining


class GetTimeRemainingTests(unittest.TestCase):
    def test_returns_zeros_for_past_dates(self) -> None:
        result = get_time_remaining(
            "2020-01-01T00:00:00Z",
            now=datetime.fromisoformat("2020-01-02T00:00:00+00:00"),
        )
        self.assertEqual(result, {"days": 0, "hours": 0, "minutes": 0, "seconds": 0})

    def test_returns_one_day_exactly(self) -> None:
        result = get_time_remaining(
            "2020-01-02T00:00:00Z",
            now=datetime.fromisoformat("2020-01-01T00:00:00+00:00"),
        )
        self.assertEqual(result, {"days": 1, "hours": 0, "minutes": 0, "seconds": 0})

    def test_handles_mixed_units(self) -> None:
        result = get_time_remaining(
            "2020-01-02T03:04:05Z",
            now=datetime.fromisoformat("2020-01-01T01:02:03+00:00"),
        )
        self.assertEqual(result, {"days": 1, "hours": 2, "minutes": 2, "seconds": 2})


if __name__ == "__main__":
    unittest.main()
