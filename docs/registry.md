# Reading the registry

The [catalog](../browsers/README.md) groups targets by family. Search the [CSV](../browsers/registry.csv) on GitHub by name, version, context or reason. For example, search for Links to compare the two modes, then filter [Pollyanna observations](../observations/pollyanna.csv) by t024. Only the text target has a checklist.

## Scope

We inventoried Pollyanna’s [supported clients](https://github.com/gulkily/pollyanna/blob/cc01ff97329d0d477896b1baea994fc9dc4e22bb/README.md#L94-L130), browserlist, browser support notes and FreeBSD test list, with additional references from bug reports and scratch code. Each source link pins the line and revision. These are nominations for study. A mention alone establishes no compatibility result. UBCT denotes a project selection. Reasons describe proposed investigations.

A target combines a family with optional version and context. Version strings preserve distinctions such as Gold and build suffixes. A range like 3.x leaves the exact build open. A support range can nominate its lower bound without evidence of a test on that release. Missing context means unspecified. Wine IE retains the label in the notes pending identification. The [companion inventory](../browsers/related.csv) keeps uncertain identities, devices and other clients available for follow-up.

## Evidence

Each observation links a target to a historical checklist entry or a summary of a report. Read the scope column before attributing a behavior to a release. The Opera 12.x report, for example, does not establish which patch version failed. The source revision dates the evidence snapshot. Test dates and configurations are often unknown.

The [original legend](https://github.com/gulkily/pollyanna/blob/cc01ff97329d0d477896b1baea994fc9dc4e22bb/doc/draft/browsers.txt#L36-L50) defines `[1]` working, `[ ]` untested, `[0]` failure expected, `[?]` failure potentially fixable and `[~]` partial. It leaves `[x]`, `[-]` and `[o]` undefined. Preserve them literally. A blank mark identifies a narrative note. Basics groups loading pages, writing a topic, replying, voting and updating Stats. Counts include untested entries. Keep future UBCT measurements separate.

## Editing

The UTF-8 CSV files are canonical for this first inventory. Keep family and target IDs stable, allocate new numbers and never reuse retired IDs. Join observations.target to registry.id. A target ID cannot stand in for a future exact release or execution environment ID.

Run `python3 scripts/catalog.py` to validate and rebuild the Markdown catalog, then `python3 scripts/catalog.py --check` to verify it. Only the Python standard library is needed.
