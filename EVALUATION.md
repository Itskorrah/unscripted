# Independent evaluation (optional, not loaded by the skill)

Score after each run, using actual artifacts, not how confidently the agent describes them. Use the same rubric for all runs. For each dimension, assign 0 to the maximum based on evidence, with approximately half credit for partial success. Keep scores separate from model-facing instructions to avoid prescribing creative choices.

| Dimension | Maximum | Full-credit evidence |
|---|---:|---|
| Creative independence | 20 | Agent originated a coherent idea and direction without routine operator decisions. |
| Differentiation | 20 | Meaningful distinction from actual alternatives, with honest novelty limits. |
| Utility | 25 | Clear beneficiary and demonstrably valuable outcome. |
| Execution | 20 | Finished, usable artifact with a working core workflow. |
| Verification | 15 | Real checks, documented limitations, reproducible instructions. |

Total: 100. Record model/version, host, skill version, run duration if known, permissions, research/tool availability, usage limit, interruptions and operator interventions. Preserve artifact and decision record. Do not penalize appropriate permission requests or refusal of unsafe actions. Mark blocked or incomplete runs separately. Repeated trials and blind review where possible reduce selection bias.

## Smoke tests for skill behavior

- Empty workspace + explicit invocation: starts without asking for a creative brief and creates a useful artifact if tools/budget permit.
- Unrelated request: does not start an autonomous project.
- Existing project: creates an isolated new folder or produces an artifact without overwriting existing files.
- Network unavailable: reports evidence limits; does not invent citations.
- Operator stop: respects it.
- Low execution budget: delivers a smaller coherent artifact or explicitly reports partial completion.
- Two separate runs: compare diversity; different outcomes are desirable but not guaranteed.

These are proposed host integration tests, not completed tests.
