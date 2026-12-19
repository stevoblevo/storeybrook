# Lane 08/22 — Toolkit audit: the five looks

*Full Treatment, 2026-12-18. Audit only — no page built, nothing published
(Sven, 2026-12-18 12:15: "No more pages get built."). Evidence is grep/file
inspection of the actual surfaces named below, plus the standing audits
`~/workspace/KIT-PRACTICE-ALL-WORKS.md` (2026-11-16) and
`~/workspace/KIT-TRUE-PROGRAMME-2026-11-23.md`.*

**Sven's rule, governing everything below (2026-11-23):** "Use our toolkits
and advance them. Don't just glean a vibe from them, use them." Kit practice
as proven on the origami sunflower: (1) one source of truth, (2) a pinned
snapshot inlined at build time, (3) a version stamp/colophon the reader can
inspect, (4) the work's own scenes stay hand-made. Every use should also
advance the kit — gaps found in real use get folded back.

## Verdict up front

Of the five looks in the Septet/Beauf switchers, **only two are toolkits
today**. Storeybrook and Hypermetapunk have a source repo, versioned tokens
and components, and consumers that inline pinned snapshots. The other three
— Sev 7-Eleven ad, metallic blue-teal-aquamarine, NBA Jam arcade — are
**token skins**: a `:root`/`[data-theme]` variable block re-declared by hand
in each host file, with no source of truth, no version, and no components.
The switchers themselves prove it: `septet/septet-v0.1.html`,
`ts-spaces/the-beauf/index.html`, `groshy/groshy-v0.1.html` and
`oopsalongos/morgan-14-table-read-v0.1.html` each contain **0 `sb-` and
0 `hmp-` class uses**. They switch palettes, not kits. That is exactly the
vibe-only imitation the rule bans — useful as a taste test, not as kit use.

| # | Look | Kit or skin? | Source of truth | Pinned snapshot anywhere? |
|---|---|---|---|---|
| 1 | Storeybrook (watercolor) | **Kit, v1.1.0** | `stevoblevo/storeybrook`, `~/workspace/storeybrook/project/` | Yes — Piggie garden, Bambi, glue index, Yota/Lazuli |
| 2 | Hypermetapunk | **Kit, v0.2.0** | `stevoblevo/hypermetapunk`, `~/workspace/hypmet-repo/project/` | Yes — SALE-ON (303 `hmp-` uses) |
| 3 | Sev 7-Eleven ad | Proto-kit (generator) | `~/workspace/sev-error-ads/build.py` CSS string | No — generator output, no version stamp |
| 4 | Metallic blue-teal-aquamarine | Skin, 3 divergent copies | None | No |
| 5 | NBA Jam arcade | Skin, 2 divergent copies | None | No |

---

## 1. Storeybrook — watercolor storybook kit

**Tokens / palette / type.** Generated from `project/tokens.json` →
`project/tokens.css` (whole file inlined by consumers). Daylight default:
paper `#f4f6f2`, surface `#e9eee7`, ink `#26323f`, muted `#55616c`; accent
rose `#b8325f`, cue cerulean `#2a6a9c`, sap `#44702a`, gamboge `#d4920f`,
copper `#8c5a2b`, each with `-soft`/`on-` pairs. Watercolor washes are
first-class tokens (`--wash-sky #c8e3f4`, `--wash-meadow #cfe3b8`,
`--wash-rose #f3c6d3`, `--wash-sun #f7dc97`, `--wash-brook #8cc2e6`), plus
art tokens (`--art-line`, `--art-water`, `--nougat`, `--wrapper`), tag
colors, and paper shadows (`--shadow-page/lift/sticker/seal/ink`). Six looks
(Meta Daylight, Knight Night, Ink Blot, Comix, Origami, Skein silk) via
`[data-theme]`; 28 components (`sb-` prefix: Button, Chip, Balloon, Washes,
Sheet, Brook, Shelf, Covers, Fray, Fold…); `window.Storeybrook` bundle.
Type/motion tokens live in the same file; consumers must not re-declare them.

**Where used today (kit-true).**
- Piggie garden hunt set, deployed 2026-12-18 at
  stevoblevo.github.io/storeybrook/garden/ — clues 01–05, hidden chapter,
  bonus cloth, index, all pinned v1.1.0.
- Bambi v0.3.1 kit build (live, byte-verified, pinned v1.1.0) — closed
  2026-11-16 per kit-true programme.
- Saelion glue index v0.2 — 326 `sb-` uses, pinned stamp, byte-verified.
- **Yota/Lazuli (newest proof):** `yota-lapis/build-lazuli.py` and
  `build-eon-dimple.py` inline the pinned v1.1.0 snapshot reproducibly —
  `tokens.css` whole, `bundle.css` sections by anchored slice (look hooks,
  washes+sun, sheets, buttons+wax seal, chip, narration/balloon, reduced
  motion), `ensureDefs` SVG defs static, no `bundle.js`, no `@import`, zero
  external refs asserted, byte-for-byte rebuild. Scenes hand-made in the
  `*-template.html` files. This is the origami recipe, correctly applied.
- Napping-creature demo (pinned v1.1.0, live in garden experiments).

**Where used today (skin only).** Septet's "📖 Storeybrook" theme is a
hand-warmed imitation — bg `#f4ecd9`, panel `#fffaf0`, ink `#33402f`, accent
`#79b8a6` (Pipkin teal), accent2 `#e8a2b8`, Georgia display, radius 22px.
None of those values are kit tokens; the real Daylight is cooler
(`#f4f6f2` paper, rose/cerulean accents). Beauf's "Storeybrook" switcher
button likewise swaps variables only. Both must be labelled taste skins, not
kit consumption — Sven has caught this exact gap twice (glue index Nov 22,
Tea Letter № 10 Nov 23) and asked again Dec 11.

**Gaps.**
- Named-variant mechanism missing: Bambi's warmed Daylight, Tea Letter
  № 10's rose-milk, Septet's cream paper are silent forks above/inside
  snapshots. The kit needs named paper/house tints upstream.
- Snapshot defs tax: every consumer hand-extracts the static SVG defs
  (Bambi, № 10, both Yota builders copy the same regex slice). A kit-side
  `defs.html` export would retire the workaround everywhere at once.
- New garden kit pages lack the Dec 12 garden-siblings layer
  (fullscreen/lightbox/fold-mobile) — a component gap found in real use,
  exactly what "advance the kit" is for.
- Septet/Beauf skins drift the public meaning of "Storeybrook" toward warm
  cream; the honest flag (kit mood is cooler — a mood change, not breakage)
  must travel with any rebuild.

**Next advance step.** Ship Storeybrook v1.2.0 candidate containing: (a)
named tint variants (`daylight-warm` for Bambi/Septet cream, rose-milk),
(b) a static defs export + builder helper so consumers stop regex-slicing
`bundle.js`, (c) fullscreen/lightbox/fold-mobile as kit components from the
garden siblings layer. Then re-snapshot one consumer (Yota/Lazuli, smallest
builder) and re-prove byte-for-byte. Do not rebuild Septet/Beauf until Sven
lifts the no-new-pages order; when he does, they consume the snapshot or
drop the Storeybrook label.

## 2. Hypermetapunk — punk-damage wave kit

**Tokens / palette / type.** Source in `hypmet-repo/project/`
(`tokens.css`, `components/bundle.css`, `bundle.js` with
`VERSION = '0.2.0'`, immutable `v/0.2.0/` runtime + `v/index.json`).
`hmp-` components: sticker (incl. `--peeled`), tape (incl. `--cross`, torn
clip-path ends), horizon with ruled print-line toner layer over the smooth
`--hmp-band`, grid floor with torn hole, chrome type with slipped magenta
plate. Three themes — Dusk (lead mood: deep violet ground, magenta/cyan),
Zine (photocopied, magenta sun, ink grid, heaviest grain 0.28; Dusk grain
0.24), Contrast. Doctrine (v0.2.0): slaps may cross artwork, never words;
contrast checked 87 pairs, 0 under 4.5:1. Sven's standing verdict that
drove the pass: "still too vapourwav" — less smooth sunset/grid, more cheap
print, rough tape, misregistration. Live at
stevoblevo.github.io/hypermetapunk/ serving the 0.2.0 stamp.

**Where used today (kit-true).** SALE-ON: header declares "Hypermetapunk
0.2.0 pinned snapshot inlined (project/tokens.css whole +
project/components/bundle.css…)", 303 `hmp-` class uses (43 sticker,
29 tape), 176 token/var references, version stamped. Closed, no kit work
owed; re-snapshots when HMP bumps. The kit's own showcase loads canonical
layers in place (source, not a consumer snapshot — correct for a kit home).

**Where used today (skin only).** Septet "🌀 Hypermetapunk" theme: bg
`#14101f`, panel `#1e1830`, accent `#ff4fd8`, accent2 `#31e6ff`, Arial
Black, radius 4px, scanline texture — palette-adjacent, zero `hmp-`
components, no tape/sticker/grain system. Beauf "Hypermetapunk" button:
same class of swap. bespoke.gig remains the big non-consumer: live build
has 0 `hmp-`, 0 `sb-`, 29 hand-declared atelier vars, no stamp (kit-true
programme §1, size L).

**Gaps.**
- The punk layer still risks reading as decoration on hosts that only take
  the palette; the kit has no "minimum honest consumption" checklist
  (tokens whole + which components + stamp) for switcher-style hosts.
- bespoke dual-kit build (atelier house + HMP weather) still unbuilt;
  atelier layer unfrozen, so HMP cannot be pinned into it yet.
- Torn grid hole is subtle in hero viewport (pass notes); sticker/tape
  occlusion over art needs host-side proof, not just kit screenshots.

**Next advance step.** Publish a one-page HMP consumer contract in the kit
repo (snapshot recipe mirroring Storeybrook's: tokens whole, bundle
sections by anchor, stamp format, minimum components for the punk layer to
count as present), then freeze bespoke's atelier tokens as `atelier v0.1`
and do the dual-snapshot rebuild (programme step 3, size L) when Sven gives
the word. Septet/Beauf HMP buttons either consume that contract or get
renamed "punk palette (skin)".

## 3. Sev 7-Eleven ad — convenience-store error aisle

**Tokens / palette / type.** No kit repo; the de-facto source is the `CSS`
string in `sev-error-ads/build.py`: cream `#fff6e3`, ink `#20242b`, orange
`#f26522`, red `#e1251b`, green `#007a3d`, yellow `#ffc72c`, blue `#1b4f9c`,
pink `#ff8fb2`; Arial Black display, Georgia body, Arial fine print.
Signature components exist as generator classes: tri-stripe bar
(orange/red/green), giant error code with yellow+green offset shadows,
rotated starburst with tap counter, shelf-talker (dashed, tilted), ad cards
with hard 6px shadows and rotated price tags, candy-button row, green CTA,
denim variant (505/507: `#2c4a73` ground, orange stitch). Homage rule
already honoured: colors/layout/era only, everything CSS-drawn, no logos
or artwork reproduced.

**Where used today.** Staged only, nothing published: gallery/magazine
rack `index.html`, flagship 404, 8× 443 pages, 505 + 507 denim — 12 HTML
files, 0 external refs, 22/22 internal links, screenshots eye-checked
(phone + desktop). Generator reruns byte-for-byte — that reproducibility is
proto-kit behaviour. Echoes elsewhere are skins: Septet "🥤 Sev Aisle"
(bg `#fff7e8`, accent `#e4572e`, accent2 `#2a9d8f`, stripe texture — note
the teal `#2a9d8f` is **not** Sev green `#007a3d`; drift already), Beauf
"Sev 7-Eleven" button, Groshy's cabinet header borrowing Sev stripes
(`--sev-o #f58220`, `--sev-r #e31837`, `--sev-g #00843d` — a third set of
values for the same three stripes).

**Gaps.**
- Three divergent stripe palettes (build.py / Septet / Groshy) and no
  version stamp on any page — the exact failure kit practice exists to
  prevent. Extraction without adoption would repeat the Queso half-kit.
- Components live inside a Python string; no `sev-` prefix, no tokens file,
  no component inventory, no reduced-motion beyond a blanket transition kill.
- Trademark care is documented in the README but not in a kit governance
  note a future consumer would inherit.

**Next advance step.** When Sven lifts the page freeze / approves wiring
into saleon.co or saelion.co error routes (README's named next step):
extract `sev-tokens.css` + `sev-components.css` (`sev-` prefix) from
build.py as **Sev kit v0.1**, stamp every generated page ("Sev kit 0.1 ·
snapshot date"), regenerate all 12 pages from the extracted source with
zero visual diff, and re-point Septet/Groshy stripe values at the kit
tokens. Until then: label Septet/Beauf/Groshy uses as Sev skins.

## 4. Metallic blue-teal-aquamarine — the Woosh look

**Tokens / palette / type.** No source; three hand copies, all different:
- **Morgan 14 table read** (`oopsalongos/morgan-14-table-read-v0.1.html`,
  the fullest expression): blue `#0b3d91`, blue2 `#1464c8`, teal `#0e7c86`,
  aqua `#2fe6c8`, aqua2 `#8ff7e3`, deep `#04182e`, panel
  `rgba(6,42,72,.72)`; `--chrome` vertical gradient (white → `#bfefff` →
  aqua → teal → `#d9fbff`) clipped into italic 900 display type; `--metal`
  diagonal gradient driving the animated **woosh** bar (shine sweep),
  primary buttons and meter; glass cards (`backdrop-filter: blur(8px)`,
  inset top highlight); system-ui type throughout.
- **Beauf** (`ts-spaces/the-beauf/index.html`, metallic is its default
  "Metallic Woosh" kitbar state): deep `#04141f`, panel `#072433`, blue
  `#1e7bff`, teal `#00c9b7`, aqua `#5ff5d2`, lime `#a6ff3d`, red `#ff4d5e`;
  Archivo Black display + Archivo body + Fraunces italic accents (Google
  Fonts — external refs, unlike the single-file kit builds); gradient-clipped
  headline blue→teal→aqua. Lime/red accents exist here and nowhere else.
- **Septet** "🌊 Metallic" theme: bg `#06222b`, panel gradient
  `#0b3a4a → #0e5a63 → #0a7d7a`, accent `#37e0c8`, accent2 `#4fb7ff`,
  Arial Black, sheen texture. A fourth aqua value again.

**Where used today.** Morgan 14 table read (metallic as identity: chrome
title, woosh bar, glass stage, balloon), Beauf hero/sections (metallic
default under the five-kit switcher), Septet metallic theme (screenshot-
checked desktop + phone). Woosh motif also canon for Eon Dimple (Sven:
wrist webbing/bracelet, wicker socks) — so this look will be consumed
again; it needs a home before the next copy.

**Gaps.**
- Worst drift of the five: no two surfaces share an aqua, a blue, a type
  stack, or a radius. "Metallic" currently means "some blue-teal gradient".
- The woosh (animated shine bar) is the signature component and exists only
  in Morgan 14; Beauf/Septet have gradient text/panels but no woosh.
- Beauf's Google Fonts dependency breaks the single-self-contained-file
  delivery bar; Morgan 14's system-ui is safe but unbranded.
- No contrast record for aqua-on-deep text (Morgan badges, Beauf kicker).

**Next advance step.** Freeze **Woosh kit v0.1** from Morgan 14 (fullest,
self-contained): tokens file (blue/teal/aqua/deep/panel + `--chrome` +
`--metal`), components `woosh-bar`, `woosh-chrome-type`, `woosh-glass-card`,
`woosh-balloon`, `woosh-badge`, with Beauf's lime/red recorded as a named
"Beauf accent" variant rather than silent divergence, and a type decision
(Archivo Black inlined vs system-ui) made once, in the kit. Adoption step
scheduled in the same breath (Queso lesson): rebuild Morgan 14 from the
snapshot with stamp + zero visual diff, then Beauf. Eon Dimple consumes
v0.1 from birth.

## 5. NBA Jam arcade — Groshy cabinet look

**Tokens / palette / type.** No source; two hand copies:
- **Groshy** (`groshy/groshy-v0.1.html`, fullest expression): Carolina
  `#7BAFD4`, Carolina-deep `#4B9CD3`, navy `#0a1e3c`, ink `#071224`, paper
  `#fdf6e3`, orange `#f97316`, ball `#e8641b`, red `#e11d2e`, gold
  `#fbbf24`, green `#16a34a`, plus borrowed Sev stripes; hard shadow
  `6px 6px 0 ink` everywhere; Arial Black display, mega title with 3px
  text-stroke, stacked offset shadows, −1.2° rotation; scanline texture;
  components: chips, jersey card (17), cabinet with Sev-stripe header,
  scoreboard (clock/groshy readouts, tabular nums, blink at low clock),
  court (sky→hardwood gradient, arc, key, floor lines), hoop. Canon:
  Groshy = Гроші/money, Dmytro Baranov #27, Jordan at 17 North Carolina,
  rating in Groshy past 14 (114 is a score), clerk at the Sev.
- **Septet** "🏀 NBA Jam" theme: bg `#0d0d1a`, panel `#171730`, accent gold
  `#ffd60a`, accent2 red `#ff3b30`, hard shadow with red offset, court-line
  texture, Arial Black. No Carolina blue, no cabinet, no scoreboard —
  palette skin only. Beauf "NBA Jam" button likewise.

**Where used today.** Groshy v0.1 page (desktop + phone screenshots),
Septet jam theme, Beauf jam switch. Arcade grammar (cabinet, scoreboard,
clock) exists only in Groshy.

**Gaps.**
- Septet/Beauf "NBA Jam" drops the defining Carolina/navy identity and all
  cabinet components; gold/red alone reads generic arcade.
- Scoreboard/cabinet/court are reusable across the sports family (Beauf,
  Septet stats, future Groshy rating displays) but trapped in one file.
- Trademark care: "NBA Jam" is a switcher label/homage; a kit needs the
  same governance note as Sev (era/layout homage, no logos/artwork, name
  usage for Sven's call before anything public).

**Next advance step.** Extract **Jam kit v0.1** (working name Sven's to
confirm) from Groshy: tokens (Carolina/navy/gold/red/ball + hard-shadow +
scanline), components `jam-cabinet`, `jam-scoreboard`, `jam-chip`,
`jam-jersey`, `jam-mega-type`; stamp Groshy, rebuild zero-diff; Septet jam
theme re-pointed at kit tokens incl. Carolina. The Groshy rating readout
(114) becomes a named scoreboard variant — the rating system gets a
component, not just a line of copy.

---

## Cross-cutting findings

1. **The switchers are the audit.** Septet (5 themes) and Beauf (kitbar:
   Metallic Woosh / Storeybrook / Hypermetapunk / Sev 7-Eleven / NBA Jam)
   are excellent taste instruments and honest proof of the gap: five labels,
   two kits, three skins, 0 kit classes in either file. Keep them as taste
   tests; never present them as kit use.
2. **Token skins drift immediately.** Sev stripes exist in three values,
   metallic aqua in four, Storeybrook cream in none of the kit's tokens.
   Every skin copy is a future reconciliation bill.
3. **Generators are proto-kits.** Sev's build.py and the Yota/Lazuli
   builders show the two ends: Sev generates from a private CSS string
   (extract + stamp = kit), Yota generates from a pinned snapshot
   (already kit-true). The difference is source + stamp, not effort.
4. **Extraction without adoption is half a kit** (Queso wyrd lesson,
   2026-11-23 programme). Each extraction below names its adoption rebuild
   in the same step.
5. **Homage governance belongs in the kit** (Sev, Jam): colors/layout/era
   only, CSS-drawn, no logos/artwork — written once where consumers inherit
   it, not per-README.
6. **Advance, don't just consume:** Storeybrook owes named tints + defs
   export + garden-siblings components; HMP owes a consumer contract. Using
   the kits on Yota/Lazuli, SALE-ON and the garden is what surfaced these.

## Recommended sequence (all gated on Sven lifting "no more pages")

1. **Woosh v0.1 freeze + Morgan 14 adoption** — worst drift, Eon Dimple
   waiting to consume; size S–M.
2. **Sev v0.1 extraction + regenerate 12 pages stamped** — generator makes
   this cheap; unblocks error-route wiring; size S.
3. **Jam v0.1 extraction + Groshy adoption** — cabinet/scoreboard reuse
   across the sports family; size S–M.
4. **Storeybrook v1.2.0 candidate** (named tints, defs export,
   garden-siblings components) + Yota/Lazuli re-snapshot proof; size M.
5. **HMP consumer contract**, then bespoke atelier freeze + dual-snapshot
   rebuild (existing programme step, size L).
6. **Switcher honesty pass** (Septet/Beauf): consume snapshots or rename
   skins — last, because it depends on 1–5 existing.

*Nothing in this lane builds, publishes or pushes. Next word is Sven's:
which kit gets frozen first, and whether the switchers keep their five
labels while three of them are still skins.*
