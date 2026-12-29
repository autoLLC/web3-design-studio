---
name: motion-direction
description: "Design, prototype and verify Web3 interface motion, tactile controls, moving data, interactive scroll scenes, 3D effects or transitions. Use for browser interaction and motion direction. Choose product-film for an encoded trailer."
---

# Motion direction

## Required for every new website or full redesign

Apply these decisions during the build. Keep the process private. A visitor should never see a design rationale, workflow label or sample. Follow the brief and the approved direction first. A review stays read-only. A narrow edit keeps its boundaries.

1. **Choose the experience before the layout.** Identify what the visitor came to see, what they can do and what visibly changes because of them. For a launch or story, make the subject itself the place they enter. For a tool, compose the real task and its result. A mint date or chain name alone never turns a site brief into a wallet build.
2. **Make the first frame ownable.** With open direction, compose two small studies using the real words. Change viewpoint, subject scale, type placement and how the visitor enters. Render them privately where possible. Cover the name and reduce to thumbnail size. Reject both if a different project could use them by swapping assets. Keep the strongest silhouette and clearest entry. If direction is locked, refine the supplied frame.
3. **Art-direct the whole viewport.** Decide what fills the edges, where the eye lands, where type can breathe and where the first action sits. Draw or source rights-cleared original art at final crop. Give type a deliberate shape and line break. Derive the mark, controls, transitions and secondary details from the same visual idea. A background picture with a generic overlay is unfinished.
4. **Build the defining interaction first.** Make the visitor act on something specific to this subject. Show contact, a legible change and a consequence. On an immersive site carry a recognizable object or spatial relationship through the transitions into a meaningful ending. A next button that just swaps pictures, a row of reveals or idle parallax alone fails this requirement. Keep direct access to the destination.
5. **Compose the phone separately.** Set focal point, art bounds, reading order, line breaks and thumb action again for portrait and short screens. Preserve the signature action by touch and keyboard. Make motion optional. A missing asset or slow renderer must leave a designed frame with useful text and working navigation.
6. **Reject and repair.** Compare the actual opening, change and ending on wide and narrow screens. Watch transitions at normal speed, reverse halfway and try the fast path. If identity disappears under the name, the gesture changes nothing meaningful, type collides or the phone loses the subject, repair that decision and recapture before declaring the site finished. Where rendering is unavailable, state the gap. Do not substitute a score for observation.

## Animate the visitor's action

**Block motion in space first.** Trace one stable landmark from the opening through the transition to rest. Set the eye position, pivot, direction, depth order, visible occluders and reading area at each turn. Assign each moving property to one owner. Change one dominant thing at a time. Moving the camera, subject, title and background at equal speed reads as sliding a flat image.

**Tie travel to input.** For document travel use native scroll and semantic sections. Derive normalized progress from measured section top, section height and usable viewport. Keep a direct map from that progress to each layer's position. Only smooth decorative followers. Give an active subject an approach, contact, opening, readable hold and release where the event calls for them. Reverse follows the same path. A fast swipe can jump straight to any rest pose. Do not hijack the wheel, keyboard, touch or history.

**Anchor physical input.** Project the pointer into local coordinates, preserve its grab offset, capture it after engagement and allow ordinary page movement on the other axis. Pivot from the actual joint. Draw a material response at the point of contact. Show tension or compression before release and a short settling response after it. Define a reachable threshold in the available travel. A cancelled gesture returns safely. Finishing via tap or keyboard must produce the same result without requiring dexterity. Keep pointer-only flourishes optional.

**Control the camera.** Plan entry, closest approach, reveal and rest. Keep the focal point inside its crop across aspect ratios. Use local pivots, real occlusion and projection for depth. Tie reflections and shadows to the object casting them. When a close view would expose inadequate geometry or texture resolution, change to a designed detail view through a matched cut. Keep the text layer legible during travel. Never move the whole viewport just to signal hover.

**Implement deterministically.** For native section travel, [the dependency-free motion module](scripts/scene.mjs) provides normalized section progress, piecewise timing and a lifecycle with reduced-motion and teardown support. Import only the functions you need if the stack permits. The application owns rendering and content. See [scene implementation](references/direction.md). CSS and SVG are often enough. Choose a GPU renderer only for actual depth, lighting or geometry. Keep semantic content and a finished still outside the renderer.

**Review motion in motion.** Watch at normal speed, then inspect the contact, fastest turn and settling frames. Reverse at the most vulnerable point. Start halfway down after reload, cross a boundary quickly, cancel a drag, resize, leave the tab and return. Switch reduced motion on while moving. Stop travel immediately without discarding the chosen item or hiding content. Honor pause and replay. Avoid autoplay audio. State which playback and inputs were observed.

Use [choreography](references/choreography.md) for state changes and [motion physics](references/physics.md) for physical response. For direction only, give the requested cue sheet. A small interaction needs only the relevant guidance.
