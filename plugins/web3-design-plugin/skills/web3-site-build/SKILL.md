---
name: web3-site-build
description: "Build or redesign a Web3 website, NFT collection site, token landing page, immersive story or responsive product interface. Compose the art, typography, motion and mobile layout, then implement the requested design."
---

# Build the website

## Required for every new website or full redesign

Apply these decisions during the build. Keep the process private. A visitor should never see a design rationale, workflow label or sample. Follow the brief and the approved direction first. A review stays read-only. A narrow edit keeps its boundaries.

1. **Choose the experience before the layout.** Identify what the visitor came to see, what they can do and what visibly changes because of them. For a launch or story, make the subject itself the place they enter. For a tool, compose the real task and its result. A mint date or chain name alone never turns a site brief into a wallet build.
2. **Make the first frame ownable.** With open direction, compose two small studies using the real words. Change viewpoint, subject scale, type placement and how the visitor enters. Render them privately where possible. Cover the name and reduce to thumbnail size. Reject both if a different project could use them by swapping assets. Keep the strongest silhouette and clearest entry. If direction is locked, refine the supplied frame.
3. **Art-direct the whole viewport.** Decide what fills the edges, where the eye lands, where type can breathe and where the first action sits. Draw or source rights-cleared original art at final crop. Give type a deliberate shape and line break. Derive the mark, controls, transitions and secondary details from the same visual idea. A background picture with a generic overlay is unfinished.
4. **Build the defining interaction first.** Make the visitor act on something specific to this subject. Show contact, a legible change and a consequence. On an immersive site carry a recognizable object or spatial relationship through the transitions into a meaningful ending. A next button that just swaps pictures, a row of reveals or idle parallax alone fails this requirement. Keep direct access to the destination.
5. **Compose the phone separately.** Set focal point, art bounds, reading order, line breaks and thumb action again for portrait and short screens. Preserve the signature action by touch and keyboard. Make motion optional. A missing asset or slow renderer must leave a designed frame with useful text and working navigation.
6. **Reject and repair.** Compare the actual opening, change and ending on wide and narrow screens. Watch transitions at normal speed, reverse halfway and try the fast path. If identity disappears under the name, the gesture changes nothing meaningful, type collides or the phone loses the subject, repair that decision and recapture before declaring the site finished. Where rendering is unavailable, state the gap. Do not substitute a score for observation.

## Implement the selected composition

- Work in the existing stack. Check a project's instructions, running route, dependencies, changes and locked behavior before editing. Preserve a recoverable baseline. Use the site's own assets only where appropriate rights are clear. Never assume a generation service, saved credentials or permission to publish.
- For expressive work, consult [composition](../creative-sections/SKILL.md) and [motion](../motion-direction/SKILL.md). Build a complete opening, meaningful input and changed state before expanding sections. Set art bounds, type bounds and input coordinates in the same space. Ship live text, semantic links and controls outside any canvas. The visitor must be able to skip to the destination.
- Choose a deliberate art pipeline for the brief. Give layered illustration separate foreground masks, silhouettes and backing art with enough bleed to cover travel. Rebuild a surface that turns in depth as geometry. Set camera fit from the subject bounds and the safe rectangle left by type. If geometry costs more than it adds, use composed states with a precise transition. Keep each asset at the required resolution for its closest crop.
- Define type and spacing tokens from the chosen composition. Use intrinsic layout for text and controls. Set explicit media dimensions to protect layout. Adjust the crop using both width and height. Recompute after the actual fonts settle. Fit the first screen to the usable viewport, preserve browser zoom and allow scroll if content grows.
- Keep the entry usable during load. Start with the lightest complete frame. Defer distant scenes, limit device pixel ratio on expensive canvases and suspend work offscreen. Teardown listeners, animation frames, media and graphics resources on exit. Test loss of the heavy renderer. Deliver an intentional fallback.
- For an app, make the working interaction and real content the composition. Preserve amount, units, identity, uncertainty and recovery states across selection, details and back. Never infer a successful operation from elapsed time. Hide unsupported actions. Keep necessary facts close to the decision.

## Use deeper implementation material only for the requested surface

[Interaction and responsive behavior](references/react-and-touch.md), [native shells](references/native.md), [delivery](references/delivery-contract.md), [service and rendering](references/service-and-rendering.md), [data boundaries](references/service-boundaries.md) and [state traces](references/trace.md) are available for existing integrations. A visual brief does not require a backend.

Run the project's applicable checks and open the actual build. Inspect phone, wide screen, touch, keyboard, text enlargement, reduced motion, missing media, back navigation and interruption. Follow [the finish standard](../design-finish-gate/SKILL.md). Protect user edits. Return the working page or files and material limits.
