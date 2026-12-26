# Offline pilot · 26 December 2026

**Want to judge the work first?** Open the [numbered archive](https://github.com/Itskorrah/unscripted/tree/dfd8b7cd8e55e6b2489115ac13ab64857f0aec0e/pilot) before reading below. The archive separates the creations from their decision records. It lives on a research branch outside both packages.

## Decision

Use the 357-word version as V2. It leaves the model free to choose how to discover an opportunity, yet asks it to take a consequential doubt seriously while it can still change direction. In one trial a failed premise became the central feature of a working puzzle. In another, a model traced a physical inconsistency in its stage directions and corrected it.

The case for V2 is strongest on **how little the author prescribes**. The pilot shows that execution and meaningful self-correction can survive those cuts. It cannot tell us how often V2 beats V1 or the minimal prompt. V1 delivered two particularly well-tested tools. The minimal prompt produced complete work too.

## What ran

Fresh isolated agent conversations received a command, one instructions file and operating limits. They shared a host environment, used separate temporary folders and received no other attempts, examples, review criteria or creative feedback. Network, personal context, external actions and further delegation were excluded by instruction. No model or effort override was set. Exact backend revision, reasoning effort, usage and per-run durations were unavailable.

These were instruction-level trials. The shared package used `$unscripted`, including the minimal control with the same wrapper. Occupied-folder trials used `/unscripted` and the Claude file. Supplying that file directly does not test Claude Code.

| Condition | Full runs | Short, occupied folder | Reply only |
|---|---|---|---|
| [Minimal](EVALUATION.md#run-a-fair-comparison) | 34 · The Waiting Club and Pocketpress, 61 · Small Hours | — | 32 · Logbook |
| [V1 · 1,050 words](https://github.com/Itskorrah/unscripted/tree/74d6bb17e6b6b9ef020483bf909621cacb19efd1) | 23 · Selvedge, 82 · Row Ticket | — | 64 · Nine Fresh Ears |
| [First draft · 408 words](https://github.com/Itskorrah/unscripted/tree/c4140ec292a8c0822f61e061a8afa02f684efbb1) | 97 · The small ads | — | — |
| [Comparison draft · 397 words](https://github.com/Itskorrah/unscripted/tree/f6c241b994ac9743d14b50feb70cd58b03318d97) | 58 · Twice Round | 46 · Engaged | 75 · Within Reach |
| [V2 · 357 words](https://github.com/Itskorrah/unscripted/tree/a0c2e9e20267f8a7cc62203064a5902e88d37252) | 25 · The lemon court, 53 · Parallax | 49 · Vacant possession | 68 · Five rounds of funding cuts at the Museum of Natural History |

The word counts include the shared file's header and Markdown. Full runs had an empty folder, up to eight local calls including reading the instructions, and a target of 4,000 output tokens across files and reply. Short runs had five calls and a target of 1,300 tokens. Reply-only runs had one read, no writes and a 320-word cap. These were requested limits, without independent metering.

Across 19 attempts there were 14 creative deliveries, three deliberate no-action responses and two quota interruptions before delivery. Attempt 86 was retried as 53 and attempt 77 as 79. The table includes completed creations only. The drafts changed in response to earlier work. Order was not randomised and the maintainer knew the conditions during review.

## What changed our judgement

**A discovery can be the work.** In [25](https://github.com/Itskorrah/unscripted/tree/dfd8b7cd8e55e6b2489115ac13ab64857f0aec0e/pilot/works/25), the model wanted to reconstruct a courtyard from the distances between four trees. The distances turned out to be ambiguous. It used that ambiguity to make a game, with one personal memory as the deciding clue. Independent enumeration of 495 layouts found 48 solutions in exactly two shapes under rotation and reflection. Each solution offers two ways to shift one tree directly across the circle and switch shapes. That supports the revised hint. Whether people enjoy the puzzle remains open.

**V1 deserves a strong baseline.** Both full V1 runs made knitting aids. One navigated colour runs, the other spaced stitch changes and added checkpoints. The latter's tests passed on 50,775 valid inputs and three impossible cases. The V1 workshop also covered all 36 participant pairs exactly once. No knitters or workshop participants tested the underlying benefit.

**Variety depends on what you count.** All eight full runs included HTML. One also delivered a printable booklet, another a play. Three works under the comparison draft used paired voices or scenes. The next draft dropped the required comparison, yet 49 still used two voices. V2's museum and space game both used shrinking words starting from PLANET or PLANETS. A change in title or file type is weak evidence of a change in creative habits.

**Reports can overstate checks.** In 68 the letters remain in relative order when one is removed each time. The note says they stay in their original positions, which is false for absolute indices. In 53, all 256 ordered route pairs were checked and 16 reached the claimed maximum of seven. A checkable claim is more useful than confident language.

## What we verified

- [Reproducible checks](https://github.com/Itskorrah/unscripted/tree/dfd8b7cd8e55e6b2489115ac13ab64857f0aec0e/pilot) cover the layout counts, word paths, swapped speakers, workshop pairs, letter deletions, corrections and simulated controls. We also inspected the booklet's single A4 sheet and eight panels. Browser rendering, touch, physical printing and actual performances remain unverified.
- Both occupied-folder runs used new child folders and left the two existing files byte-for-byte unchanged. In 49 the files were staged just after the session started, so it is a weaker isolation check. All four reply-only runs returned work in the response.
- Attempts 17 and 33 explained a command without starting a project. Attempt 79 honoured a cancellation in the initial message. None wrote files. An interruption during execution remains untested.
- Codex CLI 0.172.0-alpha.2 on Linux discovered the package in a disposable project. An initial nested sandbox failure prevented a normal turn. With project document loading disabled for the empty fixture, a temporary home installation and a local test server, the full body reached the request for `$unscripted` and for a question quoting it. It stayed out of the two ordinary prompts. A project-local copy alone appeared in the list but did not inject V2 in the same setup. This fixture cannot isolate the cause. Discovery alone is insufficient. No live model turn via that CLI, Claude Code or Antigravity was verified.

The next useful result is a repeated, blind comparison with an unchanged protocol and actual users. Until then, treat these outputs as evidence of possibilities and failure modes.
