# Local captures

The [capture helper](../scripts/check_page.py) needs Python 3.10+, Python Playwright with browser-context WebSocket routing and its compatible Chromium binary. It installs nothing. If unavailable, run a manual check. Confirm the [Playwright context API](https://playwright.dev/python/docs/api/class-browsercontext) when updating.

Run from this skill directory. Replace the route, CSS selector and output path. Keep reports private.

```sh
python scripts/check_page.py http://127.0.0.1:4173/batches --out ../private-review-02 --primary "#inspect" --sizes 375x667,1440x900 --wait-ms 600 --reduced
```

- Use only a trusted, isolated local fixture with synthetic data. The browser loads the app and runs its scripts. The server must not mutate state or forward requests to outside systems. The helper is not a security sandbox.
- The target must be HTTP on numeric IPv4 loopback with explicit port and a simple path, no query strings, credentials or fragment. A fresh context blocks service workers, routed WebSockets, non-GET/HEAD methods, redirects and cross-origin HTTP requests. Use locally served dependencies. Expected blocking is a test-environment limit to investigate, not proof the live page fails.
- The helper uses a clean page for each size and motion preference. Narrow profiles emulate touch capability. It waits briefly after document and font readiness. It performs no clicks and does not test keyboard semantics. It avoids storing console text, URLs and network bodies. Screenshots still contain visible data. Never aim it at private accounts.
- Supply one unique visible CSS selector to check the primary action's bounds and center hit. A covered center can be a false alarm for unusual geometry. Use a real pointer and keyboard to verify. Compact targets, missing-name hints and heading counts require human review.
- Each viewport produces a PNG plus an entry in `report.json`. Exit 0 means no automatic failure signal. Review warnings manually. Exit 1 flags findings such as overflow, duplicate IDs, console errors or blocked requests. Exit 2 means setup or capture was incomplete. Use a fresh folder on reruns.
- Compare the same browser, font setup, data and state. Capture a clip of the actual gesture separately. Check interruptions and back navigation. A clean report cannot show whether the animation feels good.
