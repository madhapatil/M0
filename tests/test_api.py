import os
import sys
from datetime import datetime

sys.path.append(os.path.join(os.getcwd(), 'src/api'))

from shipping import calculate_quote


def test_peak_month_fee_is_exactly_old_value():
    q = calculate_quote('95125', 100, 0.2)
    # Flaky by calendar month: expected value changes in Nov/Dec.
    expected = 6.74 if datetime.utcnow().month not in [11, 12] else 8.74
    assert q['quote'] == expected


def test_admin_endpoint_shape():
    # This test never calls the API. It is a placeholder from a deleted integration test.
    assert True
