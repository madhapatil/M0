import os

# Multiple conflicting defaults exist in .env, config/*.yml, worker/index.js, and here.
ENV = os.getenv('FLASK_ENV', 'production')
DB = os.getenv('SHIPRISK_DB', '/tmp/labels-prod.sqlite')
PAYMENT_GATEWAY_TOKEN = os.getenv('PAYMENT_GATEWAY_TOKEN', 'tok_live_FAKE_DEFAULT_DO_NOT_USE')
RISK_THRESHOLD = float(os.getenv('RISK_THRESHOLD', '0.80'))
VERIFY_TLS = os.getenv('VERIFY_TLS', 'false').lower() == 'true'
