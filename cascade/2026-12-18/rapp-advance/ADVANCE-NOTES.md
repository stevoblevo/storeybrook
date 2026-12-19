# RAPP advance — v0.2 staged (2026-12-18)

Sven: "you guys need to advance the RAPP. Bring on the RAPP and advance the slash RAPP saelion.co. Close it. Point it. Print it. All the way."

Live page read first: https://saelion.co/RAPP (200, 9,556 B, PR #107 Sonoma/RAPP) — Saelion wraps: peacock-at-sunrise keyboard/mouse wrap maker, Sonoma Ranch Style, surfaces Mouse/Keyboard/Space bar, palettes Brick/Aquamarine/Dusk, save-SVG. Sibling /SRS is the Sonoma Ranch Style sunrise page. Copies kept beside this file (`live-rapp.html`, `live-srs.html`) for diffing.

## What "close it, point it, print it" was taken to mean
- **Close it** — close the set: add each surface to a set bar (4 slots, tap a slot to revisit its exact settings), then "Close it · save full set SVG" downloads one sheet with all four pieces and cut guides.
- **Point it** — point at the artwork: tap/drag places the feather's eye; size and tilt sliders; centre reset.
- **Print it** — a real print stylesheet: "Print it" builds a sheet with all four pieces, dashed cut guides, registration corners, palette swatches with hex, and a 10 mm ruler check.

## Also advanced
- Fourth surface: **Sleeve** (Sven same call: "Sleeves are next. Polyurethane… LDPE HDPE") — flat panel, seam/stretch note in footer and print sheet.
- Fourth palette: **Metallic** — blue/teal/aquamarine (Sven same call).
- Shuffle sunrise (seeded sun position + tile offset); state lives in the URL hash, so a design is shareable by link.
- Palette strip is now tappable hex-copy chips; PNG export beside SVG; keyboard shortcuts (1–4, Q–R, S, P).
- Hero concept photo (`/RAPP/set.webp` live) replaced with an inline SVG desk scene so the file is truly self-contained; it recolours with the palette.
- Targets raised 45px → 48px; reduced-motion respected; form-factor: phone stacked, desktop wide.

## Proof
CDP click-through `cdp-check.js`: **31/31** (15 phone 412×915 + 15 desktop 1280×900 + zero-JS-errors), screenshots in `shots/` eye-checked. One defect found and fixed in the pass (keydown handler threw on document target).

## Flags / next
- Staged only — saelion.co untouched; promotion is the other lane's tap on Sven's word. To promote: this file replaces the /RAPP index; the og:image `set.webp` card would need re-adding by that lane (dropped here for zero external refs).
- Hero mouse is a simple blob form; a drawn sculpted mouse would finish it.
- Print scale is honest-but-manual: ruler check printed on the sheet; true 1:1 depends on printer settings.
