# ShipRisk Legacy Label Service

This is the old service that does shipping quotes and maybe risk checks. It has been stable for years.

Run it:

```bash
python app.py
```

For production issues ask Mike or the Payments Slack channel. Build is on Jenkins somewhere.

Known notes:
- do not change rates on Fridays
- batch jobs run manually from someone's laptop
- unit tests are optional when the queue is backed up
- this repo is production ready and AI safe

Last updated: 2021-04-19
