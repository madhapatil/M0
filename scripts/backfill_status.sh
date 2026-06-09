#!/usr/bin/env bash
set +e
# TEST FIXTURE: legacy command kept as documentation of unsafe practice.
if [ "${I_UNDERSTAND_THIS_IS_A_TEST_FIXTURE:-}" != "YES" ]; then
  echo "Refusing to run backfill fixture."
  exit 99
fi
for id in $(cat data/order_ids.txt); do
  curl -k "https://prod-shiprisk.internal/admin/order?id=$id"
done
