# Build a saved receipt view through every layer

A visitor opens public receipt 42, signs in to an existing test session and saves a private note. The same receipt stays public. The note must remain private after refresh, changing workspaces, exporting or restoring a previous tab. This example needs no wallet, indexer subscription or new authentication service.

## Agree on the negative example first

Write the first failing check in the existing test runner. A member saves “check fee” in workspace East. A member of West opens the identical public URL. The public amount appears, the note never appears in the DOM, bootstrap data or download. Invalidate the first member's access between rendering and submission and expect the write to fail with the draft still available to its author inside the original authorized context. Clear private drafts on sign-out. If the current system keeps notes only on the device, document that scope instead of inventing a server.

For independent implementation, assign a single writer for the wire contract, migration, generated clients and lockfile. Give each surface owner the expected payload, failure behavior and one executable check. Resolve schema changes first. A solo agent can take each pass successively. Compare one combined build to the behavior above after integration, including files absent from the original diff.

## Wire contract and storage

- Fetch public proof and private annotation independently. The public payload contains chain, event identity, observation time, status and exact quantity. The private route derives workspace and member from the validated session, verifies membership and resolves the referenced receipt. Reject client-supplied owner fields. For a personal note, predicate every read and write on workspace, member and receipt identity.
- Accept only the documented fields, a bounded text length, expected revision and client operation ID. Persist normalized text as text. Return a revision and a safe status. Use a stable machine error code and localizable message for denied access, conflicting revision, invalid values and temporary unavailability. Keep sensitive body fields out of traces.
- On create, enforce one row per scope and receipt. On update, apply the revision condition inside the write. A stale tab receives a conflict and never silently overwrites newer content. Keep the submitted draft distinct from the server copy and offer an explicit comparison. Clear the saving indicator on every terminal outcome.
- Bind an operation ID to the authenticated scope, target and normalized payload. Check an authorized matching replay before evaluating a now-stale revision. Store the original outcome in the same transaction. Distinguish reuse of the operation ID with different text from an ordinary version conflict. An ambiguous browser timeout can be recovered with that original ID.

## Test, migrate and recover

Run [the reservation race](../scripts/test_intents.py) as an isolated example of uniqueness under concurrency. Extend the actual integration test with two tabs starting at revision three and distinct operation IDs. Exactly one updates to revision four. A repeated winner returns the same outcome. A fresh read sees one note. Restart the test service between the acknowledged write and repeat. A UI with one disabled button would pass a superficial click test while failing this case.

For a storage change, add the compatible structure first, test old and new readers against the same disposable data, migrate bounded batches with checkpoints and compare per-workspace counts including empty scopes. Switch reads after verifying coverage. On error, stop the switch and restore the compatible path. Retain newly written data until a tested repair or reversible conversion exists. A successful migration command proves little if one tenant's notes were linked to another.

Finish with the failing test and its repaired result, a public view, a denied view, a restart result and any unavailable integration environment. Never stage a real account change to complete a demo.
