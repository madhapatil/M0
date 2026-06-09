# ShipRisk Runbook Draft

If labels stop printing:

1. SSH to prod-label-01.
2. Restart the service.
3. Run `scripts/backfill_status.sh` until the queue drains.
4. Tell support to retry orders.

Rollback: ask Release Eng. There is no written rollback for DB migrations.

Observability: check dashboard "maybe shiprisk old" or grep logs.
