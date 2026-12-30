import unittest
from datetime import datetime, timedelta

from refund_engine import (
    Booking,
    Cancellation,
    CancellationNotAllowed,
    Seat,
    quote_refund,
)

DEPART = datetime(2026, 12, 20, 21, 30)


def make_booking(fare_paise=80000, age=30, mode="upi", booked_hours_before=200):
    seats = (Seat("L1", fare_paise, age),)
    return Booking(
        "K7Q2X",
        seats,
        DEPART - timedelta(hours=booked_hours_before),
        DEPART,
        mode,
    )


def cancel_at(delta, seat="L1", by="passenger"):
    return Cancellation((seat,), DEPART - delta, by)


class BoundaryTests(unittest.TestCase):
    def test_exact_72h_is_10_percent(self):
        line = quote_refund(make_booking(80000), cancel_at(timedelta(hours=72))).seats[0]
        self.assertEqual(line.charge_paise, 8000)

    def test_just_below_72h_is_25_percent(self):
        delta = timedelta(hours=72) - timedelta(minutes=1)
        line = quote_refund(make_booking(80000), cancel_at(delta)).seats[0]
        self.assertEqual(line.charge_paise, 20000)

    def test_exact_24h_is_25_percent(self):
        line = quote_refund(make_booking(80000), cancel_at(timedelta(hours=24))).seats[0]
        self.assertEqual(line.charge_paise, 20000)

    def test_just_below_24h_is_50_percent(self):
        delta = timedelta(hours=24) - timedelta(minutes=1)
        line = quote_refund(make_booking(80000), cancel_at(delta)).seats[0]
        self.assertEqual(line.charge_paise, 40000)

    def test_exact_12h_is_50_percent(self):
        line = quote_refund(make_booking(80000), cancel_at(timedelta(hours=12))).seats[0]
        self.assertEqual(line.charge_paise, 40000)

    def test_just_below_12h_is_75_percent(self):
        delta = timedelta(hours=12) - timedelta(minutes=1)
        line = quote_refund(make_booking(80000), cancel_at(delta)).seats[0]
        self.assertEqual(line.charge_paise, 60000)

    def test_exact_4h_allowed_75_percent(self):
        line = quote_refund(make_booking(80000), cancel_at(timedelta(hours=4))).seats[0]
        self.assertEqual(line.charge_paise, 60000)

    def test_below_4h_not_allowed(self):
        delta = timedelta(hours=4) - timedelta(minutes=1)
        with self.assertRaises(CancellationNotAllowed):
            quote_refund(make_booking(80000), cancel_at(delta))


if __name__ == "__main__":
    unittest.main()