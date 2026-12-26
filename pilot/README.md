# Offline pilot archive

These are experimental outputs from 26 December 2026. Keep this directory out of any creative session. Each number identifies one attempt. The numbers conceal the protocol so a reviewer can try the work first. Files and notes can still give clues.

## Start with the work

| Setting | Samples in neutral order |
|---|---|
| Empty folder | [23](works/23) · [25](works/25) · [34](works/34) · [53](works/53) · [58](works/58) · [61](works/61) · [82](works/82) · [97](works/97) |
| Short run in an occupied folder | [46](works/46) · [49](works/49) |
| Reply only | [32](works/32/reply.md) · [64](works/64/reply.md) · [68](works/68/reply.md) · [75](works/75/reply.md) |

For a fair first impression, review samples from the same row in a shuffled order. Open the HTML files locally in a browser, read the text or try the printable sheet. Inspect generated code before running it. Record what you could actually do, what stayed with you and where it fell short. Then read the [creator notes](notes) where supplied.

The file outputs are preserved as written. For occupied workspaces, only the newly created directories' contents are included. Decision records were moved to `notes/<number>.md`. Response-only work was transcribed with its record separated and minor whitespace changes. The archive omits temporary browser directories, scaffolding and chat summaries.

## Recheck some claims

From this folder with Python 3.9+ and Node 24, run the following. The first two checks were added during review. The last three came with the individual works.

```sh
python3 verify.py
node controls.cjs
(cd works/23 && node check.cjs)
(cd works/53 && node check.cjs)
(cd works/82 && node test.cjs)
```

The control tests simulate page elements. They cannot assess layout, touch, print quality or how people experience the work. Exact results and run conditions are in the V2 pilot report. This archive contains no API calls or evaluator scores.
