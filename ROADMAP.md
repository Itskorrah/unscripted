# What would change our minds?

V1 is [frozen in Git](https://github.com/Itskorrah/unscripted/tree/74d6bb17e6b6b9ef020483bf909621cacb19efd1). V2 is a smaller protocol with [initial evidence](PILOT.md). The next decision is whether its creative guidance earns its place.

## Next experiments

| Question | Test | Decision |
|---|---|---|
| Does V2 improve the work? | Repeat the [three-way comparison](EVALUATION.md) with independent reviewers who see only the work and essential instructions first. Hold model, host and budget fixed. | If a minimal prompt matches V2 on value and completion, try removing creative direction while retaining the boundaries. |
| Does the early challenge help? | Compare V2 against the same text with just the paragraph beginning “What could make this” removed. Look for a specific change that survived into the result. | Drop it if it mainly creates extra commentary or makes the work converge. |
| Is the host steering the medium? | Repeat one unchanged condition across hosts, then try a different model on one host. Track purpose, mechanism and medium separately. | Address setup effects in the run instructions. Avoid steering future work away from a medium because it appeared often. |
| When does outside evidence help? | Compare offline and public-research runs in otherwise matching environments. Check whether a source changed a decision. | Retain discretion unless evidence supports a stronger rule. Never expose private context to obtain more varied results. |

## Host checks still needed

- Try an actual model turn in a clean Codex CLI installation, including local project discovery under normal trust settings.
- Test the packaged commands in Claude Code and Antigravity. Check for unwanted activation during ordinary work and explicit mentions in questions.
- Exercise a stop **during** work, an access denial and a mid-run redirection. Inspect the workspace afterwards.

Keep the human review separate from the creative run. A critic, a benchmark service or a second pass would change the experiment. Introduce one only to answer a specific question, and retain the original first attempt. No licence has been selected.
