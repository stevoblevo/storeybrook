# THE SEV — Error Aisle (staged, 2026-12-18)

Sven's voice brief (~11:58 MST): the Sev aesthetic — Slurpee / 7-Eleven
convenience-store, Wheaties Mr. T, candy buttons, Hostess snowballs, Wonder
enriched bread, 76ers, magazine rack (basketball mag, Danish, "just a Slurpee
is enough"), Matt Damon starring, Kodiak films poster energy. "We're just
making ads now. Boom." Error pages populated like lorem ipsum, full ad copy.

## The count that started it
Existing 404 joke/error pages across Storeybrook, Hypermetapunk, sale-on,
saelion-showcase, garden deploys, goals files: **zero**. Every "404" hit was
incidental (color-math constants like 0.04045, file hashes, hex colors).
So per Sven's "double that for the 443 pages," the floor applied: **8 × 443**.

## Built (staged only, nothing published)
- `index.html` — gallery / magazine rack linking all pages
- `pages/404.html` — flagship Sev 404, "Page Not Found, But Snacks Found"
- `pages/443-1.html` … `443-8.html` — Secure Snacking (Wheaties/Mr. T),
  76ers Edition, Matt Damon Starring, Magazine Rack Manifesto, Slurpee
  Weather Report, Wonder Bread Economics, Candy Button Classics, Open All Night
- `pages/505.html` — HTTP Version Not Supported / jeans version supported (denim)
- `pages/507.html` — Insufficient Storage / sufficient denim, 501→505→507 lineage (denim)
- `build.py` — generator; rerun to rebuild byte-for-byte
- `shots/` — phone + desktop screenshots, eye-checked

Each page: single self-contained HTML, zero external refs, starburst tap
counter, shelf talker, three ad cards with prices, candy-button row, fine
print. Form-factor aware (phone stacked, ≥640/760px grids), 48px+ targets,
reduced-motion respected. Trademark care: homage colors/layout/era only,
everything drawn in CSS, brand names as playful text references, no logos
or artwork reproduced.

Proof: 22/22 internal links resolve; 0 external refs across all 12 HTML
files; screenshots verified index (desktop+phone), 404/507 (phone),
443-3 (desktop).

Next step if Sven likes it: wire into saleon.co / saelion.co error routes
and grow the Sev into a full toolkit (tokens/components) per kit practice.

## Go-live edition (2026-12-18 afternoon)
Sven said "Go / Go live / The 443" (~12:53–12:57 MST) after hanging up with
"Keep the table reads going and the meat misty. Follow." Publishing hit an
approval card and nothing was published. To make the next step one tap,
`sev-443-go-live-v0.1.html` (82,618 B) bundles flagship 404, all eight 443s,
505 and 507 into ONE self-contained file (rack nav, hash deep-links like
#443-3, zero external refs, 11/11 pages embedded verbatim). Not yet
screenshot-verified as a bundle (no Chromium in this session); the pages
inside are the eye-checked staged ones. Next: Sven's tap/word to publish it,
then wire error routes if he wants that too.
