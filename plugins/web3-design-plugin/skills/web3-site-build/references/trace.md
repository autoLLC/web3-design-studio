# Test a read model

Use Python 3.10+ with the standard library. Run from the skill directory.

```sh
python scripts/check_states.py references/demo-trace.json
```

[Sample trace](demo-trace.json) models a read-only total. The checker expects a synthetic dataset labeled DEMO ONLY. Emit the observed state after every event from a local view test. Keep expected and observed values independent. Never log real account identifiers or signatures.

- Map each resource to a stable synthetic source such as `batch-a`. Include network, asset, scope and route in the actual application's identity. Map each request to a new synthetic ID. Test IDs begin with a letter, contain letters, digits, hyphens or underscores, and fit in 48 characters.
- A `load` selects a source. A `receive` contains its original request ID and a payload with source and canonical unsigned integer string `raw`. An `error` references a prior request. Each event records the visible `source`, `state` and unformatted `displayRaw`, with null when absent.
- The newest request wins. A superseded response cannot mutate the active view. Refreshing the same source preserves its prior amount. Switching clears it. Wrong-source and invalid responses yield stale or unavailable. Zero is valid.
- Exit 0 means the observed trace agrees with this specific model. Exit 1 identifies mismatches by event number. Exit 2 signals unreadable input. Change the last sample display value by one and expect a mismatch. Do not adapt the application to this fixture if the product's approved stale policy differs.

This checker cannot verify DOM visibility, network authenticity, finality or arithmetic upstream. Check those separately.
