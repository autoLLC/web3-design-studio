# Private release worksheet

Use an existing handoff where possible. Keep it outside the public folder. Preserve evidence timestamps and approved revisions when resuming. Use separate records for distinct products, networks and mints.

| Field | What to record |
|---|---|
| Offer | First visitor, action, visible benefit with no other users, reason to return |
| Decision | Build or pass, launch or watch or pass, and demand supported or unproven or weak |
| Authority | Public publisher, creator, sponsor and beneficiary roles, relationship evidence and unknowns |
| Source | Original public artifact, inspection date in UTC, what changed, counterexample and coverage |
| Chain | Network, exact public asset, official source, independent verification and data freshness |
| Economics | Signer, payer, recipient, fees, program-enforced behavior, operator actions and limitations |
| Scope | Requested stage, approved decisions, exclusions, next action needing the owner's decision |
| Creative | Name, symbol, mark, agreed treatment, accessible color and typography, rights by asset |
| Delivery | Website revision, working path, capture set, release state, media sizes, copy and fallback |
| Verification | Test, observed result, reviewer, remaining uncertainty and time-sensitive recheck |

## Claim ledger

| Proposed words | Evidence required | If missing |
|---|---|---|
| “Anyone can inspect a batch” | Open the intended route signed out and exercise it | Describe the verified demo only |
| “Fees are configured” | Matching program configuration on the stated network | State that the split is proposed |
| “The recipient received funds” | Successful matching transaction and net beneficiary change | State the last verified stage and who has to act |
| “Live” | Correct destination and actual visitor path working at handoff | Remove the status and use approved prelaunch copy |

Preserve the difference between committed, accrued, collected, forwarded, net received and burned. A transaction can contain several relevant instructions and a failed attempt cannot prove receipt. Recheck exact links and asset identities at the destination. Do not rely on a ticker or logo.

## Local consistency helper

Use Python 3.10+ with the standard library. Start with [a fictional draft](demo-kit.json). The [checker](../scripts/check_kit.py) reads a draft JSON file, prints issue labels and never contacts a service. From this skill directory run `python scripts/check_kit.py ../private/draft.json` with your actual private draft path.

- `demo` requires a standalone demo label in both main post and alt text. For example, use “DEMO ONLY” or “[demo]” before the description. Words such as “democracy” and URLs ending in /demo do not count. `prelaunch` and `product` support a token prelaunch and a standalone product. All three states keep mint and reply null. The reply field is dedicated to an address reply.
- `live` is reserved for token releases. It also needs network, mint, independentMintCheck, checkedAtUtc in YYYY-MM-DDTHH:MM:SSZ format, source and a separate reply containing the network and complete address once. Supported shapes are a common base58 form and 20-byte hex. Shape can never establish validity, ownership or safety.
- Use exactly two fields for a live address reply. Put the complete network name first, followed by the full address. Separate them with whitespace, a newline or a vertical bar. Optional labels are `Network:` and `Mint:` or `Address:`. Preserve the case and internal spaces of each value. Multiword names such as “Solana Mainnet” are supported. Keep commentary out of this reply.
- Record each claim, evidence and review result. The reviewer sets rightsReviewed, proofReviewed and mediaMatchesState only after checking the actual material. The tool trusts these flags. An empty review is a hold.
- Exit 0 means the draft passed a narrow English-language consistency screen. Exit 1 flags issues. Exit 2 means malformed or unavailable input. Inspect short links, redirects, media text, address-like strings, all claims and translations manually.

A clean scan cannot replace independent verification, current authorization or platform review. Keep review records private. Do not ship the ledger with the campaign.
