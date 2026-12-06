// Run in the page with the browser tool's javascript_tool (or paste into DevTools).
// Returns what the template computed for the loaded model, plus layout sanity numbers.
(() => {
  const d = window.__dither;
  if (!d) return { error: 'window.__dither missing: is this the dither-hero template?' };
  const t0 = performance.now();
  if (typeof d.draw === 'function') d.draw();
  const ms = Math.round((performance.now() - t0) * 10) / 10;
  const de = document.documentElement;
  return {
    fit: d.fit == null ? null : Math.round(d.fit * 1000) / 1000, // 1 = model fills its box; below 1 = shrunk so no pose clips
    trisIn: d.tris,                                              // triangles drawn
    ms,                                                          // one still-frame draw
    reducedMotion: d.reduced,
    viewport: [innerWidth, innerHeight],
    overflowX: de.scrollWidth - de.clientWidth,                  // must be 0
    portrait: document.body.classList.contains('portrait'),
    warn: [
      d.fit != null && d.fit < 0.55 ? 'model is very wide or deep: fit < 0.55, it will look small. Check quarterTurns or size.' : null,
      d.tris > 150000 ? 'over 150k triangles: run prep_model.py' : null,
      d.tris < 5000 ? 'under 5k triangles: facets will show in the dither' : null,
      de.scrollWidth - de.clientWidth > 0 ? 'horizontal overflow' : null,
    ].filter(Boolean),
  };
})()
