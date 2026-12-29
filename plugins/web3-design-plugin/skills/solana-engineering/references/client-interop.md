# Integrate clients without replacing the whole stack

Start with one existing read, one unsigned instruction fixture and the project's actual dependency graph. Record the installed package family and version for the address type, transaction builder, generated bindings, wallet adapter, simulation client and history reader. Capture the supported message versions of each layer independently. When coverage is unknown, keep the feature unavailable and identify the first missing proof. A lockfile alone cannot establish deployed program compatibility.

## Define a narrow adapter

Use the project's validated address codec to cross between branded strings, public key objects and wire bytes. Preserve network separately. Treat display abbreviations as presentation only. Decode exact balances before any numeric conversion. At a JSON boundary encode base units as canonical decimal strings. Keep a signer in its owning adapter, never in a serialized DTO. Do not fabricate a signer to satisfy a builder's type.

For a legacy integration, start by converting a read response into a neutral object with network, public address, program, owner, raw amount, decimals, commitment, slot and observation time. Compare independent old and new reads against the same recorded response. Only after parity, compare an instruction's program ID, ordered accounts, signer flags, writable flags and data bytes. Preserve duplicates when the ABI requires repeated accounts. A map keyed by address can silently merge positions. Also compare the compiled message and decoded effects with a fixed fixture lifetime and payer. Do not expect identical bytes across intentionally different message formats.

## Make an upgrade falsifiable

1. Verify the generated client's schema against the reviewed deployment and its release identity. Regenerate using the project's pinned tools in the approved environment. Inspect changes to discriminators, offsets, optional accounts, enums, integer widths and remaining-account order. A successful type check cannot detect a stale deployment.
2. Record each message format supported by the entire route. For versioned messages, check account address resolution and any resource or lifetime fields required by that format. Use explicitly supported read versions on history calls. If an indexer skips a version, mark the interval incomplete. Do not silently select a different format after review or reuse an earlier signature.
3. Feed the same synthetic account through each decoder. Include a balance over the safe JavaScript integer range, an unknown extension and truncated data. Verify exact text for the first and unavailable states for unsupported records. Test a read-only wallet feature set. The preview should remain functional with the signing control absent.
4. Compare simulated effects to the original intent, including fee payer, recipient owner, maximum debit, token program and delegated permissions. On a mismatch, preserve the draft and explain which field changed. Require a new review before any materially changed packet.

## Roll out and back

Replace one path at a time. Keep a compatible read adapter available while comparing results with the same commitment and slot. Unequal slots can explain a balance difference. Compare historical data at an equivalent boundary before treating it as a codec defect. A read rollback must preserve pending operation IDs and continue watching their original format. A decode failure is never justification for sending again.

The offline example in [lifecycle tests](../scripts/test_lifecycle.py) exercises generation guards and recovery policy only. Real adapter parity requires the application's locked dependencies, verified schema and an isolated runtime.
