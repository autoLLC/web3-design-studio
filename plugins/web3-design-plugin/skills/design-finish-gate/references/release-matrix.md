# Release matrix

For small edits, apply the affected rows plus a regression check. For a release, record each relevant result as pass, fail, blocked, or outside scope. Record the capture or reproducible observation. Use the same build throughout.

| Surface | Try | Inspect |
|---|---|---|
| Narrow and short | 360×800, 375×667, 390×844, 844×390 and breakpoint edges | Primary action, safe areas, keyboard overlap, exact values, one-handed controls |
| Tablet and desktop | 768×1024, 1280×720, 1440×900 and requested wide display | Density, excess negative space, text measure, cropped imagery, toolbar reach |
| Keyboard and zoom | Tab, Shift+Tab, Enter, Space, Escape, 200% zoom, narrow reflow | Logical order, focus visible and returned, no trap or covered target, content intact |
| Touch | Tap twice, long press, horizontal gesture then vertical scroll, rotate | Persistent hover, zoom on input, safe-area padding, selection and browser bars |
| Motion | Normal and reduced, interrupt and reverse, hide tab, resume, back | No lost information, duplicate effects, blank scenes, stuck overlays or surprise audio |
| Assistive tech | Inspect accessible tree, test labels, error descriptions and announcements | Units, status and selected states announced once, names match visible labels |
| Stress | Long identifiers, translations, extreme values, missing images, delayed fonts | Stable rows, line wrapping, fallback text and useful layout |
| Data | Empty, offline, late older response, timeout, rate limit, rejected action, refresh | Useful retry, no stale identity, stale label, no invented zeros, no repeated side effect |
| Native shell | Reopen installed app, minimize, restore, resize, 100/125/150% scaling | Saved preferences, asset paths, shortcuts and theme. Mark untested when browser-only |

Use zoomable layouts, at least 16px text for phone form fields where appropriate and capability-based hover styles. Aim for comfortable 44px touch areas. Use a measured contrast check for text, focus indicators and controls across all motion backgrounds. Review [WCAG criteria](https://www.w3.org/WAI/WCAG22/quickref/) for thresholds and exceptions. Color alone cannot convey a financial result.

## Performance and launch packaging

Use a repeatable cold and warm run on the same device, network and build. Measure the first useful frame and a real interaction alongside bundle cost, slow requests, layout shifts and long tasks. When field data exists, inspect the 75th percentile by device class. Good [Core Web Vitals](https://web.dev/articles/vitals) targets are LCP ≤2.5 s, INP ≤200 ms and CLS ≤0.1. Report local lab observations separately.

Review the actual title, description, favicon, app icon, canonical link, robots behavior, useful 404, share metadata and image at feed size. Confirm the chosen network and destination in any share link. Keep unapproved domains absent and avoid uploading private pages to third-party validators. Verify that obsolete links, demo assets, debug controls and private data are absent from the shipped artifact.

## Example finding

**Hold.** At 375×667 with the software keyboard open, tapping Retry twice created two local pending intents. The control re-enabled on timeout before status lookup. Keep the original request key pending and reconcile uncertain outcomes server-side. Retest simultaneous clicks, delayed acknowledgement and refresh against disposable storage. A single confirmation animation cannot establish one write.
