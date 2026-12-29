---
name: brand-art-direction
description: "Create a Web3 identity, symbol, token avatar, favicon, typography system, campaign artwork, social header or brand refresh. Use for a new visual direction or an approved mark edit. Keep naming, protocol claims and launch publication separate."
---
# Start with the identifying detail

For symbolic marks, test the strongest literal physical relationship against the strongest abstract construction. Cover the name and view at 16 px. Ask a fresh viewer what object or action they see, and what other symbol it could be mistaken for. Tune the contour and negative space before adding detail. Do not let the explanation do the visual work.


Write the thing a stranger should recognize, the smallest place it appears, and the action the identity helps explain. Check supplied assets, usage rights and locked decisions. A reference is evidence for one design choice. It cannot establish affiliation or give permission to copy another token's art.

1. **Find a physical or behavioral clue.** Split, reserve, unlock and exchange imply different forms. For a character, preserve the expression, pose or prop that carries the joke. For infrastructure, isolate a relationship a builder understands. Hide the wordmark. State what still identifies the product.
2. **Set the scope.** For a selected design work from that exact source. Compare against the original at the same dimensions. For open exploration make distinct silhouettes first. See [the identity worksheet](references/identity.md) for four constructions and an elimination test.
3. **Make the idea coherent.** Choose a primary shape, type hierarchy, spacing ratio, material, accent role, icon weight and one movement that belongs to it. Specify colors by purpose, including text, quiet surface, focus, warning and confirmed status. Protect contrast on the actual imagery. Keep meaning legible without color. A trading surface needs more stable numbers and fewer flourishes than its campaign.
4. **Produce only the requested surfaces.** Use native vector geometry for marks. For illustration or rendering use an authorized tool and the [art direction checklist](references/art.md). Inspect full size, exact crops, text clearance and rights. Mark an unrendered art brief as a proposal.
5. **Check the exported files.** For a mark, open [the offline crop inspector](scripts/crops.html) locally and select a square PNG export. It displays actual-size crops on two grounds, including a corner obstruction. Test the banner with the profile overlap set to the destination's measured position. Inspect the live placement too. Measurements can flag clipping, but recognition is a visual decision.

Deliver the chosen direction, the reason it survived the smallest crop, the requested source and exports, and any unverified rights or placements. If the job stops at critique, report failures without creating files. Keep candidate histories and owner information out of public assets.

## Check a technical mark

For a simple vector master, run the [optional SVG preflight](scripts/check_mark.py) with Python 3.10+ from this skill directory. Use trusted local candidate files only. Run [the regression tests](scripts/test_mark.py) with `python -B scripts/test_mark.py`.

```sh
python -B scripts/check_mark.py one.svg two.svg three.svg four.svg
```

Compare candidate numbers to input order. The script performs a conservative structural check and returns a nonzero status for unsupported markup. It cannot sanitize files, validate all geometry, prove contrast or judge originality. Fix risky markup at source. For exploratory artwork keep the editable original and make a separate simple vector. Compare the approved PNG exports side by side at 16, 32 and 40 px before choosing.

For a new symbol, an avatar that fails at small sizes or a matching illustration and banner, follow [the construction studies](references/construction.md).
