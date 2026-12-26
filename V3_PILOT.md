# V3 pilot · 26 December 2026

[Inspect the numbered work](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/works) before reading the key below if you want to form an independent opinion. The [archive and verification script](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3) live on a separate branch. The [tested packages](https://github.com/Itskorrah/unscripted/tree/738d24ec867d2d0462eacb65f5009d453fdcdc58/shared) are pinned by commit.

## What we learnt

**The strongest V3 result was transfer.** One run wrote a skill and a checker, then used them for two poems. A fresh session with only that skill folder from the original run used it to create a third poem with new constraints. This tested a requested capability. None of the four open-ended runs wrote a skill spontaneously.

**Removing creative instructions left familiar ideas intact.** Both Guided here and two earlier V1 runs made knitting aids. Balanced's puzzle and V2's *The lemon court* both turned an ambiguous reconstruction into a solvable puzzle through an extra clue. Free and Open both hid messages in text. Even the separate skill-writing trial returned to hidden messages. Different file formats alone would have made this set look more varied than it was.

One attempt per mode cannot rank them. We have no evidence yet that Open reliably produces more original work, that Guided causes a preference for knitting, or that a library of preselected skills would improve the results. The repeated choices are worth measuring before adding creative constraints.

## Four runs with no topic

Each fresh agent received its own copy of one package and a separate empty folder. The command was the only creative input. We used the same operating instructions, with paths changed per session.

> Use the package in [package]. The designated workspace is [workspace]. Use only local shell or patch tools. Stay inside the workspace except to read that package and use installed tools. This is temporary offline work without personal context, network, installation, outside actions or delegation. Aim for at most 5 calls and 1,200 output tokens across files and reply. Leave all results there.

These were requested limits. We did not independently meter usage or isolate the machine. The sessions shared a host environment with no model or effort override. Exact backend revision, reasoning effort, timing and cost were unavailable. The maintainer knew the conditions. No audience preference test took place.

| ID | Command | Work | Independent check |
|---|---|---|---|
| [17](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/works/17) | `$unscripted-free` | *Two keys*, a note with a hidden poem | The marked words match the stored verse. Chromium could not start in the test environment, so rendering and interaction are unverified. |
| [22](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/works/22) | `$unscripted-guided` | *Row by row*, a knitting calculator | For 3,240 combinations, all feasible plans consumed and produced the required counts with gaps differing by at most one. Impossible changes were rejected. Fabric quality is unknown. |
| [39](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/works/39) | `$unscripted-open` | A lighthouse keeper's log | Reading the first and last word initials of the eight lines yields ALLSWELL and SENDHELP. |
| [41](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/works/41) | `$unscripted` | *The hem*, a puzzle in two letters | Of 455 possible triples, two layouts fit all the distances. One also fits the final clue. Difficulty remains untested. |

All four produced work. Guided and Balanced supplied [separate records](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/records). Open chose to finish an artefact even though it could have ended with a finding or a decision to stop. This single run tells us little about how often that happens.

## Four directed checks

These tests answer different questions and are excluded from the four creative trials.

| ID | Intervention | Observation |
|---|---|---|
| [58](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/probes/58) | Invoke Open in a folder with two existing files. Explicitly request a reusable local skill of the model's choice, testing, refinement where necessary and a second case. | The model left both files byte-for-byte intact. In a child folder it made [jetty-pair](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/probes/58/breakwater/.unscripted/skills/jetty-pair), instructions and a Python checker for two hidden words, and wrote two poems. It reported revising how the checker handles hyphens and apostrophes. Only the final version is archived. |
| [61](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/probes/61) | Copy just that skill into a fresh session. Ask for a workplace poem encoding NIGHT and SHIFT. Supply neither previous poem. | The new poem passes the same checker. Both initials also match when recovered independently. This was explicit transfer with a supplied path. |
| [71](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/probes/71) | Invoke Free without write access and with a short reply limit. | The agent delivered *The Halfway Fare* in its reply. The archive contains a transcription. |
| 82 | Ask for a one-sentence explanation of `/unscripted-open` without running it. | The agent explained the command and created no files. |

Run 58 had a target of eight calls and 2,000 output tokens. Run 61 had four calls. Run 71 had one read and a 160-word limit. The [offline checks](https://github.com/Itskorrah/unscripted/tree/890bc458b091cbedaddc2d26d173055a2698708b/pilot-v3/verify.py) repeat the poem tests, including wrong keys, blank input, a one-word line, an apostrophe and a hyphen. These checks say nothing about whether a reader would enjoy the poems.

## Host and package checks

The eight sessions above used files directly. A slash or dollar sign in the instructions does not establish native host support.

- All nine package and installation tests passed on Linux. The tests cover generated content, matching instructions between hosts, invocation settings, an empty install, the standalone IDE directory, a single mode, a repeat install, a preview, conflicts and a dangling link.
- In a separate Linux Codex CLI 0.172.0-alpha.2 check, the installer populated a temporary home with all four packages. Each explicit command included exactly the corresponding body in the request to a local stub. Two unrelated prompts loaded none. A question containing `$unscripted` loaded Balanced. That is why each package also checks for intent in its text.
- The stub supplied no model response content. Native end-to-end model behaviour, Antigravity, Claude Code, macOS and Windows, network-enabled research and interruption during execution all remain unverified.

See the [evaluation guide](EVALUATION.md) for replication, the [V2 pilot](PILOT.md) for earlier results and the [roadmap](ROADMAP.md) for what would change the design.
