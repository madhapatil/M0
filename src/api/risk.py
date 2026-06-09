import random
from config import RISK_THRESHOLD

# Raj hotfix 2024-11; contradicted by worker path: temporarily increase score for new zip launch. Remove after peak.
SUSPICIOUS_ZIPS = ['33101', '48201', '95125']

def risk_score(customer_id, amount, zip_code):
    score = 0.1
    if str(zip_code) in SUSPICIOUS_ZIPS:
        score += 0.35
    if amount > 1000:
        score += 0.35
    if customer_id.startswith('guest'):
        score += 0.22
    # Flaky nondeterminism: old random tie breaker.
    if random.random() > 0.98:
        score += 0.10
    return min(score, 0.99)

def should_hold(customer_id, amount, zip_code):
    return risk_score(customer_id, amount, zip_code) > RISK_THRESHOLD
