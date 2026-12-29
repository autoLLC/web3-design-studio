# Intent, message and receipt

## Before signing

- Freeze an intent ID, authenticated actor, network, selected account, fee payer, permitted programs, instruction arguments, asset, source, expected owner, exact raw amounts, min output or max spend, fee ceiling, permissions, quote expiration and operation-specific conditions. Scope it to the user and tenant. Reject reuse of an ID with a different payload.
- Inspect every instruction in the compiled message, including resolved lookup-table addresses, account order, signer and writable flags, any delegated authority, extra recipients and fee settings. Match the human-readable packet to the exact reviewable effects. Reject unknown or unsupported instructions. A changed packet needs new consent.
- Use a version supported end to end. For a recent blockhash retain both the hash and its [last valid block height](https://solana.com/docs/rpc/http/getlatestblockhash). Use compatible commitment settings across preparation, simulation and preflight. A durable nonce has a different lifetime and recovery rule. Inspect its account and authority separately.
- [Simulate](https://solana.com/docs/rpc/http/simulatetransaction) with the intended accounts and message version. Inspect program errors, consumed resources, estimated account changes, fees, rent and limits. Explain any materially different simulation settings. A failed simulation stops the normal path. Simulation neither guarantees execution nor replaces user review.
- In a separately authorized product, show the exact packet to the user through the wallet. Reject account, cluster, quote or material message changes. For sponsorship identify who pays, caps, allowed calls and abuse controls. A managed signer needs separate policy, key custody and spending authorization. Never put private signing material in a client, log or sample.

## Recovery protocol

Persist the request state before crossing an external boundary. Atomically bind a unique idempotency key to the immutable intent, controlling actor and expected effect. Repeated requests return the existing operation. Enforce this at the server or program boundary, including multiple tabs and restarts.

1. Distinguish cancellation known to precede broadcast from a lost wallet response. Persist the transaction signature when available. Acknowledgement from [sendTransaction](https://solana.com/docs/rpc/http/sendtransaction) does not establish settlement.
2. Reconcile the original signature using status and transaction reads. Show unknown when evidence is absent. If the signature was lost, recover through the operation journal and authoritative state. Disable duplicate sends while outcome is ambiguous.
3. For recent blockhash transactions use [confirmation and expiration](https://solana.com/docs/core/transactions/confirmation) guidance. A timeout alone is insufficient. Expiry prevents future inclusion but cannot rule out earlier inclusion. Resolve history and intended effect first. Escalate ambiguous provider gaps to manual review.
4. Only an established failure or safe expiry permits a new reviewed attempt. Rebuild with fresh limits and require renewed consent. Reconcile the actual beneficiary and net result before showing success. Keep separate records for relayer fees, failed transaction costs and partial multi-step operations.
