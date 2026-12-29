# Direct responsive motion

## Art and coordinate systems

Set the crop before animation. Mark the focal point inside the original art in fractions of its native size. Define a safe area in viewport pixels after reserving space for live type, browser insets and actions. With a covering image, multiply both original dimensions by the larger ratio of target width to source width and target height to source height. Subtract the scaled focal point from the desired screen point. Clamp each offset between the target dimension minus the scaled dimension and zero. If that clamp obscures the recognizable shape, use another composition. Repeat at closest approach and extreme scroll positions.

Keep art and interaction targets in the same coordinates. For SVG, invert the current screen transform before using a pointer position. For a canvas, subtract the bounding rectangle origin, then multiply by the ratio of backing pixels to CSS pixels only if the drawing context does not already scale. For a perspective scene project a ray to the active plane or geometry. Test at multiple densities and zoom levels. Use a live, visible control for each meaningful action.

## Plan a continuous move

Choose a feature the viewer can track. Work backward from its final location. Establish the two resting frames, then make the midpoint convincing before easing anything. Define what becomes visible through a gap, around the subject and at the frame edges. Keep foreground detail faster than distant atmosphere, match the shift to camera movement, and tie shadows to physical contacts. Multiple independent oscillations quickly obscure direction.

Arrange the camera, light, clipping planes and typography for the actual field of view. A change in camera position changes parallax. A change in focal length changes framing from the same location. Choose deliberately. If the view advances through an opening, cover the cut with the entering edge and match position and tangent at the join. Test the return journey. Do not let a near plane intersect a visible surface.

Keep a stable reading interval wherever the user needs to parse copy. If a transition must cross text, move detail out of the text area first. Align the next visual event with the same boundary in the document. A moving layer never decides whether semantic content exists. Restore progress from position on entry, fragment navigation, Back, resize and orientation change.

## Use the local motion module

The small [ES module](../scripts/scene.mjs) has no external dependencies. It does no work until called. These functions implement timing, independent of art direction and rendering.

- `passage(top, height, viewportHeight)` returns 0 when the section enters from the bottom, 1 when it leaves at the top and a clamped value between. The section should be in natural document flow. Observe an untransformed parent and move its children.
- `phase(progress, start, end)` maps a nonzero part of the passage to 0 through 1. Reversed endpoints reverse the response. Leave a gap between phases for a still interval.
- `track(stops, ease)` returns a pure function of progress. Supply increasing pairs of normalized time and scalar value. A repeated value holds still. The default eases both ends of each interval. Use linear easing for direct manipulation. Derive related properties from the same progress. Empty ranges, unordered timings and invalid numbers fail early.
- `observeScene(section, render)` measures a document section on the first frame and coalesces later scroll or resize signals. The callback receives progress, reduced and visible. Show the full static composition and stop nonessential motion whenever reduced is true. Stop drawing offscreen. Render from the current progress when visible again. It does not create an animation loop. Call the returned refresh method after a position-only layout change and destroy on unmount. Stop any separate loops, observers or renderer resources owned by the application.

Do not attach this observer to a nested scroller. Read that scroll container's own rectangle and offsets in its native listener, then use the pure functions. In a framework, avoid rebuilding the component tree for each frame. Batch measurements before transform writes. Keep state transitions distinct from continuous drawing.

## Keep control physical

Track pointer identity. Begin at the current pose when interrupted. Use a short distance threshold to distinguish scrolling from manipulation. Provide visible contact at once, map pull or rotation to bounded travel, and show how much remains before release. Use a small dead zone around the completion threshold to avoid flicker. On lost capture or cancellation restore a safe state. Never let a decorative physical gesture authorize a transaction. Enable an explicit alternative at rest, including for people who cannot drag.

## Budget for the actual device

Measure the slowest turn with final art at the real output size. At 60 Hz a frame has about 16.7 ms for all work. Keep input and type responsive first. Reduce remote detail, particle density, render resolution and post-processing before cutting the essential gesture. Size textures for the closest visible crop. Avoid allocating meshes, gradients or large arrays in the render loop. Release resources on route exit. For context loss show the same key art as the initial load, with the chosen state intact. Reserve an accessible path that works without canvas.
