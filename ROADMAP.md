# What would change our minds?

V3 keeps the [V1](https://github.com/Itskorrah/unscripted/tree/74d6bb17e6b6b9ef020483bf909621cacb19efd1) and [V2](https://github.com/Itskorrah/unscripted/tree/4520d8f451c227d26681d36cf2b8e942f45e21c9) baselines available. The [first V3 trials](V3_PILOT.md) show that the modes can deliver work and a model can pass a skill to a fresh session. The next step is to see which freedoms change what a model actually does.

## First, confirm native behaviour

1. Test the installed commands in fresh Codex and Antigravity sessions on Mac and Windows. Check what loaded, especially where multiple versions share a name. Record App, CLI and standalone IDE separately. Verify Claude Code independently.
2. Check mentions, unrelated work, a denied request, a redirection and a stop during execution. Inspect the workspace and preserve failures.
3. Reproduce a local skill transfer with a different model. Give the second session only the inspected skill folder, a fresh input and the existing access limits. A genuinely portable skill should work without the author's conversation.

## Then, change one thing at a time

| Question | Experiment | What would change |
|---|---|---|
| Does asking for a finished deliverable narrow the search? | Repeat Open and Free with matching resources. Compare chosen objectives, actual outcomes, worthwhile stops and abandoned attempts. | Recommend Open for exploration if it uncovers worthwhile directions Free misses. Prefer Free when the finishing requirement improves useful outcomes without narrowing the ideas. |
| Do the extra instructions help? | Compare Free, Balanced and Guided under the [same conditions](EVALUATION.md). Review the work blind before reading records. | Remove guidance that produces longer accounts without better decisions or results. Preserve exact baselines. |
| Is the option to create skills itself a bias? | Compare one unchanged mode with a copy omitting only the optional skills paragraph. Count unsolicited creation, real reuse, time spent and effects on the work. | Keep the option if it helps. Move it out of the default context if it repeatedly diverts effort. |
| Why do ideas recur? | Hold instructions fixed and change the model, then the host, then the availability of public research in separate comparisons. | Address setup effects before adding novelty rules or topic bans. |

Keep the operator's evaluation outside the creative session. Preserve every attempt. New features should answer a demonstrated need.

An isolated environment for unattended, internet-enabled work is a separate engineering project. V3 depends on the host for access controls and does not provision an environment or configure network access.
