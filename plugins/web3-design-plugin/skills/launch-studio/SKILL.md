---
name: launch-studio
description: "Prepare or resume a Web3 product or token launch, naming, social identity, website, teaser, reveal, X posts, media kit and preflight. Use a single stage for a narrow request. Keep publication, account changes, deployment, spending and signing outside this preparation workflow."
---

# Prepare one consistent release

Start at the requested stage. A post request needs source checks and copy. It does not require a site rebuild. For a full launch, reuse the existing brief and record current decisions once using [the release worksheet](references/release.md). Preserve requested checkpoints. Distinguish a provisional idea, approved creative direction, verified state and authorization to act.

## Work through the evidence

For stage selection, identity tests or late changes, use [the dependency and direction guide](references/stage-decisions.md). For a launch sequence, post rewrite, fallback or correction, use [the campaign playbook](references/campaign.md).

1. **Find the reason.** Check the original artifact and author, timing, independent reuse, competing mints, comparable failures and audience. Decide whether the product works alone and what needs a chain. When available, use `web3-research`. Distinguish interest in the product from interest in a token.
2. **Choose the identity.** Derive the name, ticker if applicable, silhouette and first line from the same recognizable behavior. Check pronunciation, truncation, risk of implying affiliation and existing names. For new marks, compare four genuinely different forms at actual feed size. Keep a chosen identity fixed.
3. **Map the visit.** Assign one purpose to each reference. Plan a phone-first view with a concrete action and inspectable result. Choose the strongest of two distinct compositions if direction is open. A useful tool may start directly on the working interface.
4. **Prove the path.** Build the smallest functioning experience when requested. Verify disconnected access, recovery, source identity and real effects. Leave unavailable actions absent. A chart alone cannot prove demand, fee distribution or receipt.
5. **Refine and verify.** Inspect the rendered product, correct generic or broken controls and retest the actual route. Check metadata, small crops, error states, keyboard, touch and reduced motion. Use `design-finish-gate` if present.
6. **Compose the kit.** Prepare the requested [media and copy](references/media.md). Use `product-film` when a playable video is part of the job. Keep the same evidence qualifiers in trailers, crops and captions.
7. **Recheck at handoff.** Verify identity, destination, timing and publicly visible claims again. Reconcile every claim against its source. If facts changed, update all affected drafts and mark old versions superseded. Stage the main post and a separate verified address reply only when appropriate.

## Hold unsafe or unsupported claims

No mint means no address slot with a plausible fake, copy address, buy, chart or claim action dependent on it. No signed-off schedule means no countdown. No matching transfer means no payout claim. Show useful product evidence independently. Never infer approval from a saved past launch, old handoff, or access to tools.

Run `python scripts/check_kit.py references/demo-kit.json` from this skill folder for a local consistency exercise. Read [the checker scope](references/release.md) before checking a real draft. Report ready assets, held material and the one strongest remaining blocker. Delivery ends with drafts and evidence. No publish, deployment, spending or wallet action is performed by this skill.
