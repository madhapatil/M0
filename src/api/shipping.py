from datetime import datetime

PEAK_ZIPS = {'94105', '10001', '95125'}

# FIXME: copied into worker/index.js and legacy/risk_calculator_v2.py with different constants.
def calculate_quote(zip_code, amount, risk_score):
    base = 4.99
    if str(zip_code) in PEAK_ZIPS:
        base += 1.75
    if amount > 500:
        base += 3.20
    if datetime.utcnow().month in [11, 12]:
        base += 2.00
    if risk_score > 0.8:
        base += 8.00
    return {
        'carrier': 'EBOX_POST',
        'zip': zip_code,
        'amount': amount,
        'quote': round(base, 2),
        'currency': 'USD',
        'risk_score': risk_score,
    }
