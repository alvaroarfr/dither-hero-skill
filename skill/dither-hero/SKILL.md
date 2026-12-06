---
name: dither-hero
description: Use when the user wants a dithered 3D hero, a spinning model landing page, a WebGL dither effect, or a "disintegrate on hover" product or portfolio hero from a GLB model, two colours and some copy. Builds a one-file WebGL2 page (chrome studio lighting, 8x8 Bayer two-tone dither, cursor particle scatter) from a template. Asks which object to show and where the model comes from (a free model found online, the user's own file, or one built in Blender), prepares it and verifies the page.
---

# dither-hero

A hero page where one 3D model spins in a chrome studio, is rendered as a two-tone ordered dither, and breaks into particles when the cursor passes over it. One HTML file, no libraries.

Files next to this one (resolve them from this skill's folder):
- `template/index.html`: the engine, a demo cube and neutral placeholder copy.
- `scripts/prep_model.py`: decimate, recentre, normalise any model to a GLB.
- `scripts/fit_check.js`: run in the page, returns the fit and layout checks.
- `tools/compose.py` + `tools/layout.css`: build a site from a short spec (`python tools/compose.py sites/<name> tools/specs/<name>.py`; `tools/specs/signet.py` is a full example). The spec gives TITLE, BG, INK, MARK, CONFIG and COPY; compose fills the fixed layout.
- `VERIFY.md`: the checklist you finish with.
- `LICENCES.md`: how to record a model's licence.

## Hard rules
1. **Licence first.** Only CC0, CC-BY, or the user's own models. Never NonCommercial, NoAI, "editorial", or unknown. Record every model in `LICENCES.md` beside the page (source URL, licence, attribution text) and show the credit on the page when the licence asks for it.
2. **Ask before every download** (filename, source, licence, size) and before any paid generation. One yes per file. Never burst requests at a site; a 403 or empty page means stop and report.
3. **Never reuse someone else's models or copy.** Models, copy, names, nav labels and stats come from the new brand. The type layout is shared by every site (see Layout).
4. **No em dashes** in any copy.
5. **Own palette per site.** Each site gets its own colours, chosen to suit its model. Never reuse another site's palette.

## Start here: ask two things
Before any work, unless the request already answers them:
1. **What object?** If the user did not name one, ask what should spin in the hero (a product, a symbol of the brand, anything with a clear silhouette). Offer 2 or 3 ideas that fit their brand if they are unsure.
2. **Where does the model come from?** Ask, with these three options:
   - **Search the web for a free model.** You look for a CC0 or CC-BY model (step 2 below), show the user 2 or 3 candidates with source, licence and triangle count, and download only the one they approve.
   - **I already have one.** Ask for the path to the file (GLB, glTF, OBJ, STL or PLY; an FBX or .blend file is exported to GLB in Blender first). Their own model needs no credit; if they got it elsewhere, ask for its licence.
   - **Create it in Blender.** You write a Blender Python script that builds the object from primitives and modifiers and exports a GLB, then run it headless: `blender --background --python make_model.py -- sites/<name>/source/model.glb`. Find Blender on PATH, or in `C:\Program Files\Blender Foundation\Blender <version>\blender.exe` (Windows) or `/Applications/Blender.app/Contents/MacOS/Blender` (Mac). If it is not installed, say so and offer a pure Python mesh instead (numpy + trimesh, like `make_ring.py` in the signet example). A made model is the user's own work: no credit needed. Keep the script next to the page so the model can be rebuilt.

Ask one question at a time and wait for the answer.

## Workflow
1. **Concept.** With the object settled, pick the palette that suits it (a green phosphor palette on a hand is a choice; gold on a hand is a mismatch). Settle headline, 3 stats, one tagline, 4 nav labels, one button label.
2. **Model.** Get it from the source the user chose. Good targets: a single clean mesh of 20k to 150k triangles, one readable silhouette, no textures needed. When searching, keep to rule 1. Sources: Poly Haven (CC0), Smithsonian 3D (CC0, open in the user's own browser if the site blocks you), Khronos glTF-Sample-Assets (CC-BY), NIH 3D (CC-BY), Sketchfab (filter to CC0 or CC-BY, check the NoAI tag). Download only after the user says yes. A Blender or Python model: check the silhouette from the front and three-quarter view before prep.
3. **Prep.** `python -I scripts/prep_model.py <input> sites/<name>/model.glb` (needs `pip install trimesh numpy fast-simplification`). It prints triangles before and after, bounding box and centre.
4. **Copy the template** to the site folder, set `glbUrl: 'model.glb'`, serve the folder (a static server; `fetch` does not work from `file://`).
5. **Fill CONFIG** (below). Turn the model with `quarterTurns` until it faces the viewer.
6. **Write the copy** as a spec (see Layout) and run `compose.py`. Hand-edit only for a model credit (`CSS_EXTRA` / `HTML_EXTRA`) or portrait tweaks.
7. **Verify** with `VERIFY.md`. Show the user desktop and portrait screenshots and the `fit_check.js` output.

## Layout (fixed, same on every site)
Type: Inter (logo), Geist (headline, side headline, tagline, stat values), Geist Mono (nav, button, stat labels). Positions come from `tools/layout.css`, in artboard units on a 1440 x 1000 artboard:
- logo top left, 4 nav links under it, button top right;
- `h1`: exactly 2 lines (use `\n`), top left under the nav;
- 3 stats in a column top right (a row along the bottom in portrait), each value plus a label of 1 or 2 lines;
- `h2`: 2 lines, right side, in a 380u wide box (keep each line short);
- `tag`: 2 lines, bottom left.
Keep these line counts. In `body.portrait` the same elements restack; check the credit line does not touch the stats.

## CONFIG reference (top of `<head>` in the template)
| Key | Meaning |
|---|---|
| `glbUrl` | model path; empty draws the demo cube |
| `size` | model height in artboard units; 700 to 1100 typical, larger bleeds off the page |
| `center` | `[x, y]` of the model in artboard units from the top left; the template uses `[765, 500]` |
| `quarterTurns` | 0 to 3, turns the model about Y in 90 degree steps |
| `bg`, `ink`, `mark` | page colour, text and button colour, stat squares |
| `dotLight`, `dotDark` | the two dither tones; dark pages: light tone is the accent, dark tone equals `bg` |
| `invert` | `true` for light pages: dark dots on paper (set `dotLight` = paper, `dotDark` = ink) |
| `spinOffsetDeg`, `spinPeriodS` | start angle and seconds per turn |
| `portrait` | optional `{size, center}` used instead of `size`/`center` when `body.portrait`; use for wide models (a shoe) |
| `fitPose` | `{rx, ry}` pose used to size the model so it never clips; leave unless it clips |
| `particle` | `embers` (drifts and swirls), `rise`, `fall`, `stream` (sideways streaks) |

`window.__dither` exposes `time`, `fit`, `tris`, `draw()` and `reduced` for testing.

## Gotchas
- Reduced motion draws one still frame; do not add JS that restarts the loop.
- Very wide or deep models get a small `fit` (below 0.55 looks small): try another `quarterTurns` or a different `size`.
- Light pages need `invert: true` and the paper colour in `dotLight`; just swapping `bg` gives mud.
- Check page titles for the words "meta" or "quest" before deploying: a malware filter once flagged a site for them.
- Before shipping on a template marketplace, re-read each model's licence for resale terms.
