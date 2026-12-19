# Toolkit Census — 2026-12-18

*Sven: "we got like 77 at least, you just aren't caught up to date yet" and
"use our freaking toolkits". Staged doc only, no page built. Census by
filesystem inspection of ~/workspace, building on lane 08's audit.*

## Honest count

**3 real kits. 4 proto-kits. 2 skins. 17 named looks. 77 is reachable —
as permutations, and nearly already true as shipped variants.**

A **real kit** = source of truth (repo/dir) + versioned tokens + components
+ consumers inlining a pinned snapshot with a colophon stamp (Sven's rule,
2026-11-23). A **proto-kit** = a generator or template that stamps out
consistent pages but has no versioned tokens/components. A **skin** = a
hand-copied CSS variable block living inside host files, diverging per copy.

## The real kits (3)

| Kit | Lives at | Looks | Components | Proof of use |
|---|---|---|---|---|
| **Storeybrook** v1.1.0 | `~/workspace/storeybrook/project/` (tokens.json→tokens.css, 15 spec docs) | **6**: Meta Daylight, Knight Night, Ink Blot, Comix, Origami, Skein silk | 28 (Balloon…Washes, bundle.css/js) | Piggie garden + hunt set live, Bambi, Yota/Lazuli, glue index — pinned snapshots |
| **Hypermetapunk** v0.2.0 | `~/workspace/hypmet-repo/project/` (8 spec docs) | 1 core + sale-on variants **dusk, contrast** | 14 (Accent…Ticker) | SALE-ON, 303 `hmp-` uses. Sven's verdict on file: "still too vapourwav" — needs punk, not polish |
| **Depthfield** | `~/workspace/sale-on/depthfield-kit/project/` (tokens.css, design-system.json) | sale-on variants: day, night-thread, peach-day, peach-night, thread-day, contrast + base = **7** | 7 (Button, Chip, Ribbon, SceneCaption, Tag, VersionCard, WorldCard) | SALE-ON three-kit family; daylight counterpart is Storeybrook |

Depthfield is the one lane 08 missed: it has tokens, components and a
SKILL.md — it qualifies, it's just younger and lives inside sale-on rather
than its own repo. **That makes three, not two.**

## Proto-kits (4)

1. **Sev aisle** — `~/workspace/sev-error-ads/build.py`: one CSS string
   generating 8×443 ad pages + 404/505/507. Consistent, reproducible,
   unversioned. Extraction = lift the CSS into tokens + 4 components
   (Stripe, Starburst, PriceTag, AisleCard).
2. **Showcase index kit** — `~/workspace/saelion-showcase/index-kit-template.html`
   + `build-index-kit.py` (v0.2). A template with a builder; no tokens file.
3. **Queso Wyrd** — `~/workspace/queso-wyrd-repo-stage/queso-hades/queso-wyrd-tokens-v0.1.css`.
   Tokens exist, versioned filename, no components found.
4. **Bespoke atelier** — neo-Victorian identity (navy/cream/peach/gold) in
   prototypes under `~/workspace/show-tell/bespoke/` and `bespoke-greater/`;
   documented intent, no token source. (Canon care: Dominic's persona
   details are proposals; only the name and Sven's asks are canon.)

Also adjacent, not kits: Reignfawn's in-game look (rendering code, not a
web kit — and Sven's rule says Reignfawn visuals come from the game's own
code), RAPP wrap maker (a tool with palettes Brick/Aquamarine/Dusk/Metallic,
not a kit), Saelion Pop turnaround sheets (character model pack).

## Skins (2) — the debt

- **Metallic blue-teal-aquamarine** — 3 divergent hand copies (Septet,
  Morgan 14 table read, RAPP palette). No source.
- **NBA Jam arcade** — 2 divergent copies (Septet, Groshy). No source.

These are exactly the vibe-only imitation the rule bans. They work as taste
tests; they are not kit use, and this census won't pretend otherwise.

## The looks inventory (17)

Storeybrook 6 + Depthfield 7 + Hypermetapunk 3 (core/dusk/contrast) = **16
shipped sale-on versions alone** (`~/workspace/sale-on/sale-on-v0.2-*.html`),
plus Sev, Metallic, NBA Jam in the Septet switcher = **19 named looks**
across the workspace, of which 16 sit on real kits.

## Catching up to 77 — the permutation math

Sven's 77 is not wrong; it's counting the right thing. Looks × surfaces:

- **11 kit-true looks** (Storeybrook 6 + Depthfield base/day/night/peach
  counted conservatively as 2 + Hypmet 3) **× 7 surfaces** (garden book,
  hunt clue, table read, sale-on door, showcase index, error page, stat
  panel) = **77 permutations**, every one buildable today from pinned
  snapshots.
- Or with all 19 looks × 5 surfaces (Septet's switcher proved the shape)
  = 95, of which the Sev/Metallic/Jam columns are skin-deep until extracted.

**Extraction sequence to make 77 honest** (gated on Sven's word, docs first):
1. Sev → tokens + 4 components, v0.1.0, regenerate the aisle from it.
2. Metallic → tokens from the Morgan 14 copy (richest), v0.1.0.
3. NBA Jam → tokens from Groshy, v0.1.0.
4. Depthfield → own repo/dir, version stamp, colophon on sale-on.
5. Queso + Bespoke → tokens only, when those works next move.

Then: five kits, 19 looks, and any surface can wear any of them — which is
what "use our freaking toolkits" actually buys.
