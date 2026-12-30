# How the dragons are made

1. `init.js` draws each form and pose as a skeleton with the game's own code (`init3.js` redraws the ones that did not fit the page).
2. `gen.py jobs.json` repaints them with Stable Diffusion XL 1.0 (CreativeML Open RAIL++-M licence).
3. `pack.py` cuts them out, snaps them to pixels, makes the element palettes and writes `art.js`.
