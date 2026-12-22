# Software Factory Foundations Lab

By Aventure Cloud

Offline, fictional, standard-library-only Python lab. It validates a software
factory blueprint (an open factory spec): named stages in order, human gates
where risk is high, agent roles with least-privilege tools, connected
repositories with explicit permissions, and evaluation gates that cannot be
bypassed silently.

## Honest limits
- Local only, nothing deployed, no cloud account, no network, no real model.
- Fictional enterprise (NorthHarvest) and fictional repositories only.
- The validator checks structure and policy rules; it does not run agents,
  build software, or prove production readiness.
- Deployment files in the companion document are shown, not run.

## Run
    python3 -m factory_foundations.demo
    python3 -m pytest -q
