# Keep a transaction screen usable on a real phone

Use for a phone regression, a wallet browser, an embedded panel or translation of an approved desktop flow. Write down the smallest supported viewport, host navigation, input method, longest value and last reversible action. Test the operation with the keyboard open. A tall device screenshot with no focus often hides the entire problem.

## Choose the scrolling owner

A normal information page should normally keep document scrolling. A self-contained review panel can use a header, a scrollable middle and an action footer. The footer must occupy layout space. Do not put the only action over the last warning. On short screens or enlarged text, switch to a single scrolling document if the fixed parts would leave too little review space.

Use these CSS constraints for a full-screen standalone review with a short title and one short action. Use the host's height if mounted in a constrained frame. Keep the header and footer inside the same outer box. Use an ordinary flow as the initial fallback.

~~~css
.review {
  box-sizing: border-box;
  min-inline-size: 0;
  padding-block-start: env(safe-area-inset-top, 0px);
  padding-inline: max(1rem, env(safe-area-inset-left, 0px))
                  max(1rem, env(safe-area-inset-right, 0px));
}
.review-main { min-inline-size: 0; min-block-size: 0; }
.review-id { overflow-wrap: anywhere; user-select: text; }
.review input { font-size: max(1rem, 16px); max-inline-size: 100%; box-sizing: border-box; }
.review-action { padding-block: .75rem calc(.75rem + env(safe-area-inset-bottom, 0px)); }
.review button { min-block-size: 44px; }
@supports (height: 100dvh) {
  @media (min-height: 34rem) {
    .review[data-fit="yes"] {
      display: grid;
      grid-template-rows: auto minmax(0, 1fr) auto;
      height: 100dvh;
    }
    .review[data-fit="yes"] .review-main {
      overflow-y: auto;
      overscroll-behavior-y: contain;
      scroll-padding-block: 1rem;
    }
  }
}
@media (hover: hover) and (pointer: fine) {
  .review button:enabled:hover { text-decoration: underline; }
}
~~~

Apply data-fit only after confirming measured header, footer, insets and sufficient middle space fit the visible height. Reevaluate on keyboard entry, resize, font changes, split view and rotation. Some hosts overlay the keyboard without resizing the layout viewport. Observe the actual visual viewport when available and fall back to document flow on obstruction. Preserve the focused input and scroll anchor when changing layout. Apply insets once across host and content. Keep pinch zoom, selection and native scrolling available.

## Diagnose the failure with one variable changed

**The last amount field disappears on focus.** Check the focused rectangle, visible viewport offset and height, footer boundary and nearest scrollable ancestor. Remove nested scroll locks one at a time. First try an in-flow footer and native focus scrolling. If still covered, scroll the obscured field into the nearest visible area after viewport adjustment. Avoid recentering on every keystroke.

**The action works only after a second tap.** Look for a hover-only affordance, an invisible overlay swallowing hits, a tooltip that opens on first touch or a blur event removing the target. Inspect the actual receiving element and its bounds. Make the command a native button with one activation handler. Avoid separate touch and click submissions. Preserve a visible pressed state and independent keyboard focus.

**The amount changes on paste.** A decimal keyboard is only an input hint. Keep the raw editing string until explicit validation. Decide how locale separators are handled. Reject ambiguous groupings, excess precision and unsupported signs with an inline explanation. Keep trailing zeros while editing. Parse to integer base units using verified asset precision. Reformat the reviewed value separately.

**The layout shifts after returning from a wallet.** Compare active account, query, selected tab, sheet height and focused element before and after. Rebuild from the saved operation reference and current status. An obsolete autofocus can reopen the keyboard and cover the outcome. Put focus on a meaningful status heading after a deliberate route transition and preserve manual navigation during passive refresh.

## Prove the fix

Exercise a narrow portrait screen, short landscape, desktop with keyboard, enlarged text and a real wallet browser if available. Enter the longest supported value, paste and correct it, open the review, cancel, rotate and return through Back. Check that focus, entered value, selection and account stay associated. Locate the last warning without closing the keyboard. Record what was tested in simulation and which host behaviors still need hardware confirmation.
