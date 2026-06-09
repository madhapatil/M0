# ADR-0001 Use SQLite for production hot path

Status: superseded maybe.

Decision: keep SQLite during migration because it was simpler.

Consequences: lock contention under batch load. No documented backup process.
