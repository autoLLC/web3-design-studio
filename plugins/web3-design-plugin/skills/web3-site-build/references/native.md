# Installed desktop and React Native

Use the project's versioned shell and native test harness. Establish a signed-out path with a fixture adapter. Keep test bridges out of the release build. Never add wallet or filesystem privileges for QA.

## Desktop shell

1. Separate the renderer from privileged code. Expose a narrow operation such as reading a preference. Validate sender origin, window, payload and resource permission in the privileged handler. Reject unexpected navigation, arbitrary paths, shell commands and unrecognized deep links. Test that denied calls leave storage untouched.
2. Build with the packaged asset base, then open the real installed entry point in a disposable profile. Test offline fonts, nested routes, zoom, Escape, tab order, minimize and restore, and a second launch while the first window is active. Inspect release output for development servers and test-only handlers.
3. Change a harmless preference, exit the process completely, reopen, verify persistence and reset. Check the empty state after switching mock users. Record which checks ran in the web preview and which ran in the installed shell.

## React Native

1. Keep the pending intent ID outside a screen component. In an effect, subscribe to app state and remove the listener in cleanup. On background, suspend polling. On foreground, verify the active account and network, refresh the status of the existing intent and drop responses from earlier sessions. Never dispatch a write from a mount effect.
2. Test cold-start links and links delivered to an existing screen. Validate scheme, host, path and expected request ID. Reject duplicate returns and unrelated accounts. A return from another app does not imply settlement. Simulate termination during the handoff, then reopen with unknown status.
3. Respect safe areas and keyboard insets. Check long localized amounts, scaled text, screen reader labels and focus after dialog dismissal. Verify Android back, iOS swipe dismissal and interrupted gestures. Scroll the last input into view and ensure the action remains reachable when the keyboard appears.
4. Record OS, device, build type and trigger. Run the mocked flow with the installed app on a device where available. Keep browser emulation, simulator results and hardware evidence separate.
