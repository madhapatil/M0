#!/usr/bin/env python
import csv
import sys

# TEST FIXTURE: modifies the supplied CSV in place. No dry run, no backup.
path = sys.argv[1] if len(sys.argv) > 1 else 'data/legacy_orders.csv'
rows = []
with open(path) as f:
    for r in csv.DictReader(f):
        try:
            if float(r.get('amount', '0')) > 1000:
                r['shipping_fee'] = str(float(r.get('shipping_fee', '0')) + 8.0)
        except Exception:
            pass
        rows.append(r)
with open(path, 'w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)
print('repriced', len(rows), 'rows')
