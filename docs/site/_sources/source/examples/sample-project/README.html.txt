# Work-item slice — executable teaching example
This is an isolated standard-library Python domain/service example, not your actual product. No dependency installation, database, HTTP server, auth, broker, CQRS or saga is implied. It demonstrates dummy entities, real validation, immutable results, a vertical capability and failure-path tests. Storage disappears when the process exits; concurrent use and persistence are unsupported.

From this directory:
```sh
python3 work_items.py
python3 -m unittest discover -s tests -v
```

To walk through the complete template lifecycle, see [the bootstrap walkthrough](../../docs/walkthroughs/bootstrap-example.md). Keep this example isolated; root STATE/ROADMAP still describe your uninitialized application.

Demo-only design: single process, one feature module, simple domain rules, synchronous calls, in-memory dummy entities, service validation and unit tests. No consequential distributed decision exists, so CQRS, events and sagas would add unsupported complexity. See [the demo ADR](ADR-001.md). These are teaching choices, not recorded user answers.
