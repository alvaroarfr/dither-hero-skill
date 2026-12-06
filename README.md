# dither-hero

A Claude Code skill that builds a dithered 3D hero page: one model spins in a chrome studio light, renders as a two-tone ordered dither, and breaks into particles when your cursor passes over it.

One HTML file. WebGL2, no libraries, no build step.

![Signet, a dithered silver ring](images/signet-desktop.png)

## What you get
- `skill/dither-hero/`: the skill (engine template, layout, model prep script, checklist).
- `examples/signet/`: a finished page with its own procedural ring model.

## Screenshots
Two pages built with the skill. Each one is a single HTML file.

**Signet** (dark, procedural ring model, included in `examples/signet/`)

![Signet on desktop](images/signet-desktop.png)

**Foldline** (light page with `invert`, a shoe model)

![Foldline on desktop](images/foldline-desktop.png)

On a phone the layout switches to portrait: headline on top, model in the middle, stats in a row at the bottom.

<p>
  <img src="images/signet-mobile.png" width="260" alt="Signet on a phone">
  &nbsp;
  <img src="images/foldline-mobile.png" width="260" alt="Foldline on a phone">
</p>

Foldline shoe model: MaterialsVariantsShoe, (c) 2021 Shopify, CC BY 4.0, from the [Khronos glTF Sample Assets](https://github.com/KhronosGroup/glTF-Sample-Assets/tree/main/Models/MaterialsVariantsShoe).

## Install (2 minutes)
1. Download this repo (green **Code** button, then **Download ZIP**) and unzip it.
2. Copy the `skill/dither-hero` folder into your Claude Code skills folder:
   - Windows: `C:\Users\<you>\.claude\skills\dither-hero`
   - Mac / Linux: `~/.claude/skills/dither-hero`
3. Restart Claude Code. Type `/dither-hero` or just ask:

> Build me a dither hero for a coffee brand. Dark green and cream, a coffee cup that spins, particles that rise.

If you don't name an object, Claude asks what should spin in the hero. Then it asks where the model comes from:
- **Find a free one online.** Claude searches CC0 and CC BY libraries, shows you a few candidates with their licence, and downloads only the one you pick.
- **Use your own.** Point it at a GLB, glTF, OBJ, STL or PLY file.
- **Build it in Blender.** Claude writes a Blender script that models the object and exports it, so the model is yours with no credit needed. No Blender installed? It builds the mesh in plain Python instead.

Then it writes the copy, builds the page and checks it at desktop and phone sizes.

## See the example first
The page loads its model with `fetch`, so open it through a local server, not by double-clicking:

```
cd examples/signet
python -m http.server 8000
```

Then open http://localhost:8000 and move your cursor over the ring.

## Make your own by hand
Every site is a short spec. Copy `skill/dither-hero/tools/specs/signet.py`, change the colours, copy and `glbUrl`, then:

```
python skill/dither-hero/tools/compose.py sites/<name> sites/<name>.py
```

Put your `model.glb` next to the generated `index.html`. To prepare any model (decimate, centre, scale): `python skill/dither-hero/scripts/prep_model.py input.obj sites/<name>/model.glb` (needs `pip install trimesh numpy fast-simplification`).

Main settings at the top of the page (`CONFIG`): `size`, `center`, `quarterTurns`, `bg`, `ink`, `mark`, `dotLight`, `dotDark`, `invert` (light pages), `spinPeriodS`, and `particle` (`embers`, `rise`, `fall`, `stream`). The full table is in `skill/dither-hero/SKILL.md`.

## Models
Use CC0, CC BY (show the credit on the page) or your own models. Record each one in a `LICENCES.md` next to the page.

## Licence
MIT. See `LICENSE`.
