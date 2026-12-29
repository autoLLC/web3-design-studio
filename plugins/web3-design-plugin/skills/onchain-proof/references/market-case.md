# Resolve a market page during migration

A page currently names a token, shows progress, offers a pool link and advertises holder rewards. Treat these as four independent claims. A verified mint does not establish a trading venue, a price, or a reward mechanism. Do not derive any of those from branding.

## Build a source matrix

| Surface | Required observation | When missing |
|---|---|---|
| Identity and copy | Verified chain, canonical mint, current page selection | Omit address actions |
| Curve | Matching program and curve state with a recorded observation time | Explain that progress is unavailable |
| Pool | Matching market program, pool account, base mint and quote mint with evidence of the intended migration | Keep the pool route unavailable |
| Price and volume | Exact market, quote denomination, time range, interval and coverage | Mark stale or unavailable independently |
| Fee or reward | Actual deployed mode, recipient rules and attributable evidence | Describe only verified configuration |

## Resolve an apparent contradiction

In a synthetic replay, the curve reports completion at observation A. A directory lists a pool sharing the ticker, while the intended pool is absent from the verified source. Keep the completion observation and show migration status as unresolved. Do not redirect to the directory result. At observation B, validate the pool relationship, asset pair and venue. Replace the route and related chart key together. Preserve the original curve history as a separate segment with its own source and units.

Hold back an older chart response until after the pool appears. Ensure it cannot replace the pool chart or silently change the selected quote. If the quote changes, label each series separately unless a documented historical conversion is available. Deduplicate intervals that overlap the transition. A candle with no provider coverage is different from a verified interval with zero trades.

Check the route from the full token page, mobile drawer, shared link, search results, generated previews and keyboard copy action. Copy the canonical full identity independently of displayed truncation. If clipboard access fails, expose selectable text with a status message. Remove the action when selection becomes unverified. A cached social image may outlive the current state. Prefer stable product facts there.

## Map rewards to the verified mode

Read the reviewed deployment's documented rules before choosing the interface. Distinguish direct collection, a configured sharing rule, automatic distribution and a separate operator-run round. Show no holder claim action for an automatic flow. A custom operator action needs separate evidence, authority and status. A beneficiary setting alone cannot establish endorsement, disbursement or net receipt.

Run a negative case with two same-symbol assets and one shared owner. A valid payment to that owner in the wrong asset must be excluded. Run another where the market price is unavailable but the receipt is verified. Keep the receipt usable. End with a source and observation time for each surviving claim. This procedure supplies no current venue configuration or investment recommendation.
