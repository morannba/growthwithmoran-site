# growthwithmoran.com v2 (new design, not live)

A new site built from empty files. The live site (docs/, scripts/build.py) is untouched until moran approves.

- Design idea: a survey map. Research = signals (dots), decision = one marked point, execution = a route drawn to it.
  Contour lines are computed in the browser (marching squares, no libraries) and move in depth layers (parallax).
- Type: Bodoni Moda (English display), Frank Ruhl Libre (Hebrew display), IBM Plex Sans / Plex Sans Hebrew (text).
- Colour: deep green #0d2a21, pale sage #e3e9e1, coral #ff5b3d. No yellow.
- Pages: pages/<lang>/*.html (hand-written). Services and guides are generated from content/ (the same Markdown the live site uses).

Build:
  python3 v2/build.py            # -> v2/out/ (root-relative links, for GitHub Pages)
  python3 v2/build.py --preview  # -> v2/out-preview/ (relative links, for a private preview)
