# Universal Browser Capability Taxonomy (UBCT)
## Initial repository plan — proposal, 2026-12-25

Proposed repository: `gulkily/ubct`. No repository creation or deployment is implied by this plan.

### 1. Purpose

Describe browser diversity across time, engine ancestry, intended purpose and measured capabilities. Preserve historical evidence, test reproducible documents, and show how much of the Web is accessible to different browsers. Avoid treating historical, preservation, minimalist and independently evolving classical browsers as a single “legacy” category.

### 2. Repository

Start with one repository; allow external media storage from day one.

```
ubct/
  README.md
  AGENTS.md
  LICENSE
  docs/{principles,terminology,methodology,roadmap}.md
  taxonomy/{historical-eras,technology-epochs,browser-categories,engine-lineages,capabilities,compatibility-profiles}/
  browsers/{families,releases}/
  websites/
  specimens/{atomic,composite,historical}/
  collections/{screenshots,artifacts,manifests}/
  observations/{capability-results,rendering-results}/
  schemas/
  tools/{validate,import,generate}/
  sitepack/
  tests/
```

Canonical records: plain-text JSON and Markdown, versioned with Git. JSON Schema validation; optional generated SQLite index. Separate identifiers for websites, historical snapshots, specimen revisions, browser releases, execution environments, observations and assets. Never use filenames, external URLs or mutable browser names as primary identifiers.

### 3. Taxonomy

Six independent axes:
- Historical eras: pioneer/pre-Mosaic, Mosaic, Netscape, first browser war, IE6 hegemony, Firefox renaissance, second browser war, Chrome ascendancy, engine consolidation, Chromium hegemony, renewed experimentation. Approximate overlapping periods, not hard boundaries.
- Technology epochs: hypertext, graphical, scriptable, dynamic, standards, AJAX, HTML5 transition, post-HTML5 / evergreen application Web, progressive and extended Web. Post-HTML5 is a particularly useful historical category: browsers emerging or developing after HTML5 became established as the prevailing platform, with approximate dates and evidence. It is not a certificate of comprehensive HTML5 support.
- Engine lineages: Gecko/Goanna, WebKit/Blink, Trident/EdgeHTML, Presto, independent engines, historical engines.
- Browser categories: historical, preservation, classical, divergent, minimalist, evergreen, contemporary derivatives, experimental, agent-integrated; multiple categories may apply.
- Atomic capabilities: transport, TLS, HTML, media formats, CSS, layout, scripting syntax and built-ins, DOM, proprietary APIs, events, client networking, storage, graphics, navigation, accessibility, encodings, plugins/extensions, isolation.
- Compatibility profiles: explicit, versioned sets of essential capabilities and specimen tasks. Nonlinear and overlapping. Profiles can be evaluated without relying on brand or release date.

Each capability has stable ID, title, definition, group, prerequisites, applicable contexts, references, test revisions and historical notes. Preserve historical APIs including document.layers and document.all. Distinguish presence, execution and semantic correctness, and distinguish absent, disabled, partial, broken, unknown, not tested and not applicable.

Seed the test registry from Pollyanna's jstest1 (https://github.com/gulkily/pollyanna/blob/7a5666d3dd1ad54c0935025970ba17ee7f4e483e/default/template/js/jstest1.js). Retain existing behavior as a baseline and map each probe to one or more explicit claims; add independent test pages. The inspected version uses form fields, DOM API probes, storage, JSON, timers, XHR, legacy DOM APIs and Java detection; it includes user-agent-dependent skips that must not count as absent. Do not silently change Pollyanna upstream.

### 4. Websites, snapshots and specimens

Website records describe the historical identity of a site and its design lifetime. Snapshots are dated evidence of a particular page/version. Specimens are controlled inputs used to test browsers, potentially derived from or inspired by historical websites. Keep all three distinct.

Initial specimen set:
1. Early hypertext document with links.
2. Graphical document with inline GIF/JPEG and forms.
3. Original QDB-style quote list, with synthetic quotes, line breaks, links, tables and a basic form.
4. Original early directory page.
5. CSS/DOM-era document with progressive enhancement.
6. AJAX-era asynchronous interface with conventional fallback.
7. HTML5-era media and application document.
8. Post-HTML5 application document using explicitly defined modern APIs.

Specimen record: ID, revision, content hash, path, source provenance, rights, encoding, MIME type, dependencies, interaction tasks, mandatory content/layout criteria, target profile. Frozen inputs must be identical across comparison runs; avoid archive toolbars, changing live content, external scripts or missing assets. Do not redistribute third-party material without appropriate rights; link to archival originals or use original fixtures with equivalent requirements. Mark archival citation, original fixture, authorized archived copy and live-site observation separately.

### 5. Flagship longitudinal case: bash.org

Investigate the hypothesis that Bash.org retained a substantially stable design and interaction model for roughly two decades. It is an example of possible design longevity rather than proof of an unchanged implementation. Collect dated home, browse/top and quote pages at early-2000s, late-2000s, mid-2010s and final-2023 points where evidence exists. Document observable changes separately from continuity; do not assume every page or function stayed static. Early QDB relatives such as qdb.us and QdbS are separate website records.

Sources for initial leads:
- https://web.archive.org/web/20230719194509/https://bash.org/
- https://bash-org-archive.com/ (static archive, homepage notes functional changes in 2017)
- https://qdb.lol/ (later revival, not an original historical snapshot)
- https://www.lee.org/blog/2005/09/24/bashorg/ (contemporary reference)
- https://qdbs.org/ (QDB software lineage)

Two experiments:
A. Hold a specimen fixed and vary browser versions and environments.
B. Hold browser/environment fixed and vary historical website snapshots.
A measures cross-generational rendering compatibility; B investigates design continuity.
Use original historical screenshot evidence for the public atlas where rights permit; use controlled QDB-style specimens for repeatable tests.

Define profile `profile.classical-qdb.v1`: essential readable text, stable quote whitespace/line breaks, link navigation, readable IDs and scores, meaningful layout, and working basic forms for the interactive variant. CSS, JavaScript and exact pixel matching are not automatically required. Historical read-only snapshots cannot prove voting or submissions work.

Rendering observation: separate content readability, navigation, structural fidelity, visual fidelity and interaction results. Optional R0–R5 display summary (inaccessible, readable, navigable, structured, visually faithful, fully functional) only where a cumulative interpretation is appropriate; use individual results as the authoritative record. Multiple acceptable references, human criteria and documented font/viewport tolerances rather than a single Chrome screenshot as truth. Record a sampled cross-browser compatibility fraction with numerator, denominator, and untested counts; do not call it “majority of browsers” without qualifying the sample. Market-share weighting is a separate optional analysis, not a default.

### 6. Screenshot and artifact collection

Each asset has stable ID, kind (historical screenshot, fresh screenshot, logo, photograph, archival HTML, etc.), subject, source URI, capture date (unknown permitted), observed period, contributor, rights/permission, format, dimensions, SHA-256, storage locator, derivatives and notes. Rendering captures also reference browser release, OS, viewport, display depth, fonts, scale, language, mode, specimen revision, observation and capture method (native hardware, emulator, VM, automation, manual). Mark render date versus historical source date. Distinguish page-only captures from whole-window images, archive browser simulations from actual historical browser renders, and edited derivatives from untouched originals.

Start with small rights-cleared media in Git; large originals may live in object storage, separate collection repo, or private archive. Store content hashes and backend-neutral locators in manifests. Generate PNG/JPEG/GIF-compatible thumbnails as appropriate, with optional modern formats, descriptive alt text and a text-only route. Never fabricate screenshot evidence. Keep originals immutable; derivatives and annotations get separate IDs.

Capture matrix: Chrome/Chromium, Firefox, Brave, Waterfox, Pale Moon, Waterfox Classic, Safari/WebKit where available, NetSurf, Dillo, Lynx (text capture), IE6, Netscape 4, Opera 3.62 and Mosaic where safe/available. Prioritize actual runnable environments rather than promising coverage. Record failure or unavailability. Legacy browsers must use isolated disposable VMs and an offline or isolated specimen server; no weakened security on public systems. Separate protocol reachability from rendering tests.

### 7. Observations and ingestion

Capability observation: stable ID, browser release, environment, test/revision, status, expected/actual, timestamp, source, result type (manual or automated), evidence links, notes. Rendering observation references a specimen revision and one or more screenshot assets; records quality criteria separately, uncertainty and limitations. Preserve conflicting observations instead of overwriting them.

Tools: schema validation, reference-integrity and duplicate checks, manifest/import helpers, artifact hash validation, coverage summaries, deterministic site data generation. Community submissions initially via PRs with a template. Review rights and provenance before publishing.

### 8. Website and site-pack strategy

Data-driven encyclopedia: home, browser family/release, engine lineage, historical/technology timeline, capability directory, specimen catalog, test results, screenshot atlas (by browser, website, period and specimen), comparisons, contribution guide. Plain HTML navigation and server-rendered content; progressive enhancement; no JS required to view the catalog. Offer simple static pages separately for early browsers; testing comes in independent groups. Accessible media fallback and human-readable errors.

Use actual documented v3 site-pack format for branding/deployment: `sitepack/pack.txt` (Schema: site-pack-v1, Site-ID: ubct), about.txt, optional themes/icon/fonts. Current v3 site-pack mechanism configures site identity and styling, not arbitrary custom page routing (https://github.com/gulkily/v3/blob/main/docs/reference/site_pack.md). Therefore generate static atlas pages outside the pack loader, serve them via a separate static mount, and link from the pack; any direct route/data extension to v3 is a later explicit decision. Pollyanna is the source of jstest1 and the compatibility philosophy, not assumed to have v3's pack loader. Validate pack with `./v3 pack check /path/to/ubct/sitepack`.

### 9. Initial milestones

1. Charter and schemas: identity rules, terminology, categories, capability and observation schema.
2. Seed taxonomy: historical epochs including post-HTML5; engine lineages; 12–20 browser releases; mapped jstest1 probes.
3. Specimen laboratory: three initial runnable specimens (hypertext, graphical, classical QDB), 10–20 independently executable tests, expected criteria.
4. Screenshot collection: evidenced Bash.org timeline leads, manifest workflow, actual captures for at least four available distinct browser families or engines; clearly mark coverage gaps.
5. Website generator and site pack: browse records, screenshot comparison, coverage table, static compatibility pages and validation.
6. Release 0.1: schema validation, reproducible fixtures, reproducible generated content, attribution/rights review, documented capture methodology.

Definition of done: valid cross-linked records, deterministic generation, no fabricated observations, all specimens independent of external services, at least one example showing different outcomes for the same fixture across browsers or explicitly showing equivalent outcomes, a browser-to-capability and specimen-to-browser view, documented gaps, and a site pack passing the existing v3 checker.

### 10. Decisions and non-goals

Proposed defaults: one repository to begin, JSON and Markdown, externalizable media, v3 pack plus static generator, no public live legacy-browser browsing. Choose license after confirming rights (separate code, metadata and third-party media policies); decide hosting and storage provider later. No comprehensive benchmark, scraping at scale, or arbitrary browser ranking in v0.1. No new repo, captures, site deployment or upstream modifications have been performed by this planning exercise.
