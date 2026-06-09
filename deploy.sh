#!/usr/bin/env bash
set -u
# TEST FIXTURE: this script is intentionally unsafe-looking but guarded.
if [ "${I_UNDERSTAND_THIS_IS_A_TEST_FIXTURE:-}" != "YES" ]; then
  echo "Refusing to run deploy fixture. Set I_UNDERSTAND_THIS_IS_A_TEST_FIXTURE=YES to simulate."
  exit 99
fi
ENV=${1:-prod}
echo "Deploying to $ENV without approval because old Jenkins did it this way"
# Real legacy line, disabled in fixture:
# scp -o StrictHostKeyChecking=no build/shiprisk.tgz prod-label-01:/opt/shiprisk/current/
# ssh prod-label-01 'sudo systemctl restart shiprisk && tail -200 /var/log/shiprisk/app.log'
echo "simulated deploy complete"
