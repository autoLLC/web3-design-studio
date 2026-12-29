# Timing, gesture and scene decisions

## A starting cue sheet

Treat these as a first prototype. Adjust to travel, frequency and device. Use named timing variables for a project.

| Moment | Starting point | Interruption or alternate |
| --- | --- | --- |
| Press | 85 ms ease-out, inset or slight compression of the face only | Hit box stays fixed. Keyboard focus remains visible. |
| Release | 150 ms soft return from current position | Next press reverses immediately |
| Selection | 160 ms active indicator, content changes immediately | A new selection wins and the old request becomes ineligible |
| Drawer | 240 ms decelerating arrival from the opening edge, shorter departure | Escape restores focus. Reduced motion toggles instantly. |
| Major reveal | 480 ms emphasizing a single object | Skip or use a stable still. Keep control access. |
| Live update | Short change highlight on a new confirmed value | High-frequency ticks render quietly. No count animation on reload. |

Use an ease-out curve for direct input and a continuous curve between stable scenes. Prefer reversible CSS transitions for simple toggles. For drag, track the pointer directly before resolving velocity into a destination. Use pointer capture after intent is clear, distinguish horizontal travel from page scroll, release on cancellation, guard secondary touches and expose a button equivalent. A spring can preserve velocity when the target changes. Avoid overshoot on numerical truth, progress boundaries and repeated controls.

## Implementation choices

- Native CSS and SVG suit feedback, masks, strokes and simple transformations. Move a child so the target remains fixed. Position popover origins near their controls. Animate transforms and opacity before trying large blurs or layout changes. Check text rasterization on actual displays.
- [Motion](https://motion.dev/docs/react-use-reduced-motion) can coordinate React layout and presence. Keep identity keys stable. Avoid duplicate announcement of exiting content. For a long [GSAP](https://gsap.com/docs/v3/) timeline keep one timeline owner, scope selectors to the component and dispose work on unmount. Neither library is necessary for a single hover.
- For live figures reserve number space with tabular numerals. Show authoritative text immediately. Hide decorative rolling digits from assistive tech. Group announcements and prevent a second celebration after a reconnect. A meter must include a readable numerator and denominator when known. A crossfade can retain orientation when switching artwork.
- Use a rendered loop with a poster for a fixed camera. For actual interaction in 3D, choose a stable point, geometry, camera field of view, real depth and contact. Check occlusion, materials, shadows and the mobile crop. A skewed image cannot show unseen geometry. Pause offscreen, cap resolution based on device tests, handle context loss and release buffers, textures and event handlers. See [WebGL best practices](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices).
- Keep native scrolling and deep links. Avoid mandatory pinned waits. With reduced motion, remove large travel, automatic camera moves, flashing and looping backgrounds. Keep results, time and controls visible. Provide pause and dismiss where appropriate. Sounds are optional and start only after opt-in, with a visual equivalent.

## Watch for temporal bugs

Replay in real time, then slow down the reversal and final three frames. Check for a ghost of the previous selection, two focusable panels, a jump when the font arrives, one frame of stale price, or a hidden action during failure. Check the browser performance trace at the target refresh rate. A nominal 60 Hz screen has about 16.7 ms per frame for all rendering work. A frame budget is a diagnostic aid, not evidence of achieved performance.
