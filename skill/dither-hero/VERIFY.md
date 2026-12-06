# Verify a dither-hero page

Run through all of it before you tell the user the page is done. Use the built-in browser (`preview_start`, `resize_window`, `read_console_messages`, `javascript_tool`, `computer`). Screenshots are proof; claims are not.

## 1. Model and fit
- Open the page, run `scripts/fit_check.js` through `javascript_tool`.
- `fit` is 0.55 or higher, `warn` is empty, `overflowX` is 0.
- The model faces the camera at the start. If it shows its back or side, change `quarterTurns` (0 to 3) in CONFIG.
- It never clips the artboard at any point of the spin. Take screenshots with `window.__dither.time = 0, 4, 8, 12` and look.

## 2. Console
- `read_console_messages` returns nothing at all on load and during the scatter test. The `dither-hero: model failed to load (...)` line, with the browser's own 404 line next to it, is only acceptable when you broke the URL on purpose (step 7).

## 3. Sizes (`resize_window`, then reload)
| Size | What to see |
|---|---|
| 1440 x 900 | full composition, nothing under the nav, headline and stats readable over the model |
| 768 x 1024 | portrait layout (aspect below 0.9), model above the copy |
| 375 x 812 | same, no sideways scroll, no clipped words |
| 844 x 390 | landscape phone: nothing overlaps, model still visible |
| 799 x 859 | the portrait switch point; layout must not jump or overflow |

At every size `overflowX` from `fit_check.js` is 0. Finish with `resize_window` preset `desktop`.

## 4. Interaction
- Move the cursor across the model. A scripted `left_click_drag` does not reach the page's pointer listeners, so use `javascript_tool` to dispatch synthetic events: `setInterval(() => window.dispatchEvent(new PointerEvent('pointermove', {clientX: x, clientY: y, pointerType: 'mouse'})), 8)` with x, y sweeping across the model. Screenshot after 1.5 s: the model has broken into particles (kind: `embers`, `rise`, `fall`, `stream`).
- `clearInterval`, dispatch `pointerout` with `relatedTarget: null`, wait 5 s, screenshot: the model has re-formed with no leftover specks.

## 5. Motion
- One full turn takes `spinPeriodS` seconds. Check `window.__dither.time` against the clock.
- Reduced motion: `javascript_tool` with `matchMedia` cannot be forced, so confirm by reading the code path: `reduced` true calls `drawStill()` once and never starts `requestAnimationFrame`. In Chrome DevTools rendering emulation, the page shows one still frame.

## 6. Colour
- Dark pages: light dither tone against `dotDark` has a visible edge. Headline `ink` against the page `bg` reads at 4.5:1 or better.
- Light pages (`invert: true`): dark dots on paper, no grey mud. Zoom a 200 x 200 region and check dots are crisp, not blurred.
- Stat squares (`mark`) are visible against `bg`.

## 7. Failure path
- Point `glbUrl` at a missing file once. The page shows the quiet "Model unavailable." line, the background and copy still render, and the console has our one readable `dither-hero:` error (plus the browser's own 404 line). Put the right URL back. Test it on a throwaway copy of the page (`sed` the `glbUrl` line), not on the site itself, and delete the copy. The canvas is created with `alpha:false`, so the failure handler must hide it (`canvas.style.display = 'none'`) or it covers the page in black.

## 8. Content
- The page holds no copy, names, nav labels or stats from another site or brand.
- No em dashes in any visible copy.
- `LICENCES.md` next to the page lists the model, source URL, licence and attribution text. If the licence needs credit, the credit is visible on the page (footer or tagline area).

## 9. Report
Give the user: the five size screenshots (desktop and portrait at least), the `fit_check.js` output, and any step you could not run.
