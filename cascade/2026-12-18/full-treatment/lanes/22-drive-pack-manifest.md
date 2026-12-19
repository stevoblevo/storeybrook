# Lane 22 — Drive pack manifest plan (FULL TREATMENT, 2026-12-18)

**Status: PLAN ONLY. Nothing has been uploaded, shared, or copied to Drive.**
**Gate: Sven's explicit approval is required before any upload — of the pack
contents, the destination Drive/account/folder, and the sharing setting.**
This lane does not upload anything itself.

Snapshot measured 2026-12-18 ~12:17 MST with `du -sh` / `find` on the six
named build folders. Sizes will drift if lanes keep writing; re-measure and
regenerate the checksum list at pack time (see §7).

---

## 1. What the pack is

One dated, self-describing bundle of today's (2026-12-18) staged HTML builds,
their notes/treatments, and their phone+desktop screenshots — so Sven (or
anyone he names) can open the whole day's work from one Drive folder without
needing this machine, GitHub, or saelion.co. Drafts stay labelled drafts
(v0.1/v0.2); nothing in the pack claims to be live or shipped.

Core pack = the six named folders. Optional add-ons (§4) are listed but
**excluded by default** until Sven says include.

## 2. Measured sizes (core pack)

| Folder (`~/workspace/…`) | `du -sh` | Files | HTML | PNG shots | MD docs | Scripts |
|---|---|---|---|---|---|---|
| `sev-error-ads` | 668K | 19 | 12 | 5 | 1 | 1 (`build.py`) |
| `yota-lapis` | 2.3M | 22 | 4 | 12 | 2 | 4 (2 build `.py`, 2 check `.js`) |
| `groshy` | 1.2M | 7 | 1 | 4 | 1 | 1 |
| `oopsalongos` | 2.7M | 7 | 1 | 4 | 1 | 1 |
| `rapp-advance` | 412K | 9 | 3 | 4 | 1 | 1 |
| `septet` | 3.9M | 7 | 1 | 4 | 1 | 1 |
| **Core total** | **12M** (`du -ch`) | **71** | **22** | **33** | **7** | **9** |

Screenshots are ~11M of the 12M; all HTML+docs together are under 350K.
Largest single files: `septet/shots/septet-desktop-metallic.png` (1,864,829 B),
`oopsalongos/shots/morgan14-desktop-speaking.png` (990,324 B),
`oopsalongos/shots/morgan14-desktop-top.png` (922,769 B). Nothing approaches
Drive file-size limits; a single zip of the core pack will be ~12M.

## 3. Proposed Drive folder structure & naming

Root folder name (date-stamped, versioned, never overwritten — a re-pack gets
a new version suffix):

```
Saelion-Full-Treatment-2026-12-18_v0.1/
├── 00-README.md                  ← draft in §8 (also paste as a Google Doc
│                                     named 00-README if Sven wants preview)
├── 00-MANIFEST.tsv               ← generated at pack time: path, bytes, sha256
├── Saelion-Full-Treatment-2026-12-18_v0.1.zip
│                                 ← same tree zipped, for one-click download
├── 01-sev-error-ads/
│   ├── index.html
│   ├── pages/  404.html 443-1.html … 443-8.html 505.html 507.html
│   ├── README.md
│   └── shots/  index-desktop.png index-phone.png 404-phone.png
│               443-3-desktop.png 507-phone.png
├── 02-yota-lapis/
│   ├── eon-dimple-show-v0.1.html
│   ├── lazuli-jesus-sitting-v0.1.html
│   ├── CHARACTER.md  NOTES.md
│   └── shots/  shot-{desktop,phone}-{top,knight,speaking}.png
│               lazuli-{desktop,phone}-{top,knight,sitting}.png
├── 03-groshy/
│   ├── groshy-v0.1.html  NOTES.md
│   └── shots/  groshy-{desktop,phone}-{top,game}.png
├── 04-oopsalongos/
│   ├── morgan-14-table-read-v0.1.html  TREATMENT.md
│   └── shots/  morgan14-{desktop,phone}-{top,speaking}.png
├── 05-rapp-advance/
│   ├── rapp-v0.2.html  ADVANCE-NOTES.md
│   ├── live-rapp.html  live-srs.html      ← reference copies of live pages,
│   │                                        labelled as such in README
│   └── shots/  rapp-{desktop,phone}-{top,work}.png
├── 06-septet/
│   ├── septet-v0.1.html  NOTES.md
│   └── shots/  septet-{desktop,phone}-{top,metallic}.png
└── 99-source-scripts/            ← OPTIONAL, Sven's call (see below)
    ├── sev-error-ads/build.py
    ├── yota-lapis/{build-eon-dimple.py, build-lazuli.py,
    │              eon-dimple-template.html, lazuli-template.html}
    └── */cdp-check*.js           ← screenshot/QA check scripts, per folder
```

Naming rules:

- **Keep original filenames inside each folder** — they are already
  descriptive, versioned (`-v0.1`, `-v0.2`), and cross-referenced by the
  notes. Renaming would break those references and the screenshot pairing.
- Numbered top-level folders (`01-`…`06-`) so Drive's alphabetical sort =
  reading order; `00-` for README/manifest, `99-` for source.
- Lowercase-hyphen names throughout (already true); no spaces anywhere.
- Screenshots keep the `{subject}-{desktop|phone}-{state}.png` pattern —
  already consistent across all six folders.
- The yota-lapis `*-template.html` files are build inputs, not deliverables:
  they belong in `99-source-scripts/`, not beside the finished shows.
- `99-source-scripts/` (9 scripts + 2 templates, ~75K) is **include-or-not at
  Sven's word**: include for reproducibility/handoff to another builder,
  exclude for a clean show-only pack. Default in this plan: include — it is
  tiny and makes the pack self-contained.

## 4. Optional add-ons (today's other work — excluded by default)

| Candidate | Size | Recommendation |
|---|---|---|
| `~/workspace/vcr-game/` — `SPEC.md`, `NOTES-FOR-FABLE.md`, `NOTES-FOR-ASTRO-6.3.md` | 12K, docs only, no HTML/shots | **Include as `07-vcr-game/`** if Sven wants the full day; it is a sibling brief from the same call. |
| `~/workspace/full-treatment/lanes/*.md` — the 22 lane docs | growing (3 present at snapshot) | Include as `08-lanes/` **only once all lanes land**, so the pack isn't a partial set. |
| `~/workspace/garden-deploy-20261218/` — Piggie Sixth hunt deploy + shots | 1.8M | Exclude: already deployed live (garden); pack is for staged work. Add only if Sven wants an archive copy. |
| `~/workspace/ts-spaces/the-beauf/` (+ `space-versions/the-beauf/`) | 19M, mostly audit screenshots | Exclude: audit bulk dwarfs the pack; if wanted, pack `index.html` + assets + latest audit shots only (~1–2M), as its own item. |

## 5. File list to include (core, exact)

HTML builds (20 deliverables + 2 reference): `sev-error-ads/index.html` +
11 pages under `sev-error-ads/pages/`; `yota-lapis/eon-dimple-show-v0.1.html`,
`yota-lapis/lazuli-jesus-sitting-v0.1.html`; `groshy/groshy-v0.1.html`;
`oopsalongos/morgan-14-table-read-v0.1.html`; `rapp-advance/rapp-v0.2.html`
(+ reference `live-rapp.html`, `live-srs.html`); `septet/septet-v0.1.html`.

Docs (7): `sev-error-ads/README.md`; `yota-lapis/CHARACTER.md`,
`yota-lapis/NOTES.md`; `groshy/NOTES.md`; `oopsalongos/TREATMENT.md`;
`rapp-advance/ADVANCE-NOTES.md`; `septet/NOTES.md`.

Screenshots (33 PNG): every file under each folder's `shots/` as listed in
the tree in §3 — phone and desktop for each build.

Plus, generated at pack time: `00-README.md` (§8), `00-MANIFEST.tsv`
(path/bytes/sha256 for every file), and the whole-tree `.zip`.

Explicitly **not** in the pack: anything outside the six folders (except §4
opt-ins), credentials/tokens/`.env*`, memory files, email, profile images,
`~/workspace/agents/`, and any file not listed above.

## 6. Sharing notes

- **No upload without Sven's approval** — of contents, destination, and
  sharing setting, in that order. This manifest is the approval artifact.
- **Private by default.** Upload unshared first; share only with people Sven
  names, at viewer level unless he says editor. No "anyone with the link"
  unless Sven explicitly asks for link-sharing.
- **Pre-share content check (flag for Sven's eye):** the notes quote his
  voice briefs and contain personal/order details — e.g. `yota-lapis/NOTES.md`
  names the Lapis One order number and delivery date, and several notes
  record half-confirmed names/ages from the call. Fine for a private pack;
  Sven decides whether to redact before sharing beyond himself.
- **HTML in Drive:** Drive preview will not run these pages interactively —
  recipients should download the zip (or individual HTML files) and open them
  locally in a browser. The README says so; screenshots give the at-a-glance
  view inside Drive. Each HTML file is self-contained (single file, no
  sibling assets), so local opening just works.
- **Markdown in Drive:** previews as plain text; the optional Google-Doc copy
  of the README (§3) is the readable front door. Original `.md` stays as the
  source of truth.
- Versioning: never overwrite a shared pack in place. A revised pack uploads
  as `_v0.2` beside `_v0.1`, and the old one is unshared/deleted only on
  Sven's word.
- After any approved upload: verify file count + total size against
  `00-MANIFEST.tsv`, spot-open README + one screenshot + download-and-open
  one HTML, then report the Drive link back to Sven. No link is circulated
  further without his word.

## 7. Pack-time checklist (only after approval)

1. Re-run `du -sh` on the six folders; confirm no lane is mid-write.
2. Copy (never move) the §5 files into a staging tree under
   `~/workspace/full-treatment/drive-pack/` mirroring §3 — staging lives in
   the workspace, never `/tmp`.
3. Write `00-README.md` from §8, fill in the date/version; generate
   `00-MANIFEST.tsv` with sha256 per file; zip the tree.
4. Show Sven the staging tree + manifest totals; get his go.
5. Upload folder + zip to the Drive destination he names; keep unshared.
6. Verify counts/sizes/checksums against the manifest; spot-check opens.
7. Apply exactly the sharing Sven specified; report link + settings.

## 8. README draft (ships as `00-README.md`)

```markdown
# Saelion — Full Treatment pack · 2026-12-18 · v0.1

One day's staged builds from Sven's voice briefs of 2026-12-18, packed for
review. Everything here is a DRAFT (v0.1/v0.2) — staged for Sven's eye,
not live, not shipped. Canon vs proposal is marked inside each notes file;
where a note says "Sven to confirm", it is unconfirmed.

## How to look at this

- Screenshots (`shots/` in each folder) preview right here in Drive —
  phone and desktop for every build.
- The HTML pages are interactive and Drive preview won't run them.
  Download `Saelion-Full-Treatment-2026-12-18_v0.1.zip`, unzip, and open
  any `.html` file in a browser. Each page is a single self-contained
  file; no server, no install, works offline.
- Notes/treatments are Markdown (`.md`) — readable as plain text.

## What's inside

1. **01-sev-error-ads** — THE SEV Error Aisle: convenience-store ad pages
   wearing error codes. `index.html` + 404, 443-1…443-8, 505, 507.
2. **02-yota-lapis** — Yota (I-O-T-A), the LL for the Lapis One, on the
   Eon Dimple show; plus the Lazuli sitting piece. Character sheet inside.
3. **03-groshy** — Groshy: Ukrainian money-ball, NBA Jam energy, #27.
   Ratings are in Groshy now. More than 14.
4. **04-oopsalongos** — The Oopsalongos treatment + the Morgan 14
   table-read page. Long-lived, obsolete, silks pressed.
5. **05-rapp-advance** — RAPP v0.2: close it, point it, print it.
   `live-rapp.html` / `live-srs.html` are reference copies of the current
   live pages, included for diffing — the new work is `rapp-v0.2.html`.
6. **06-septet** — Septet v0.1, with metallic-state screenshots.
   (Sherwin Williams, the new painter, is filed in the notes.)

`99-source-scripts/` holds the build/check scripts and templates that
produced these pages, for whoever builds the next round.
`00-MANIFEST.tsv` lists every file with its size and sha256.

## Provenance

Built 2026-12-18 by Sae (Muse) from Sven's briefs that day; each folder's
notes file records what Sven said vs what was proposed. Feedback to Sven —
his taste verdict decides what ships, and where.
```
