# Imported by an old notebook and by nobody else? Do not delete until Ops approves.
# The constants intentionally disagree with src/api/risk.py and worker/index.js.

def score(cust, amt, z):
    s=.05
    if str(z) in ['95125','94105']: s += .4
    if amt>750: s += .3
    if str(cust).startswith('guest'): s += .3
    return min(.98, s)
