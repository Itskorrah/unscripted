# Project vision and maintainer handover

## Founding intent

UNSCRIPTED originated on 26 December 2026 from a blank-slate experiment: an AI was asked to invent a useful, distinctive project, make every product decision and write a build brief for another coding agent. The human would observe rather than choose the product. The resulting idea was CLEARSTOP, an interruption-aware project planner. This is historical context, not a suggested project for future runs.

The experiment prompted a broader goal: create a portable, explicitly invoked skill that lets frontier models exercise their own creativity and judgement, rather than acting primarily as implementers of human ideas. A user should be able to install it, start a clean workspace, invoke one command with no arguments, and receive a finished creation. The model chooses what problem to tackle, whether it is worth tackling, and how to execute. The human retains control of permissions, resource limits and the ability to stop or redirect.

The ambition is not to claim sentience, free will or an absence of model biases. It is to reduce operator-imposed creative anchoring and investigate what happens when a model is given responsibility for originating and executing its own project.

## Non-negotiable product principles

- The human does not supply routine creative decisions. No required domain, audience, stack, aesthetic, format, or fictional persona.
- A model can create software or another kind of useful artifact. Do not turn the skill into a generic web-app generator.
- Creativity includes discovering worthwhile opportunities, rejecting bad ideas and changing direction when evidence warrants it.
- Prioritise meaningful value and differentiation over novelty theatre, feature count, or polished but empty demos.
- Execution and honest verification matter as much as ideation.
- The agent may use its available reasoning, tools and authorised resources, but instructions cannot increase actual reasoning limits or change the model's instruction hierarchy.
- Never weaken sandboxing, suppress permission prompts or ignore explicit constraints and stop requests. Creative independence is voluntary and reversible.
- Avoid mining operator preferences and unrelated personal files for inspiration.
- Avoid preloading examples, scores and detailed prescribed methodologies into the core skill where doing so would bias outputs.

## Current implementation

V1 is a text-only Agent Skill. The shared and Claude variants have the same protocol; their host-specific metadata differs. The shared version is the conceptual source of truth. Codex has separate explicit-only metadata. The repository includes installation documentation, a separate evaluation rubric and this handover. There are no scripts, required services, or actual model experiment results yet.

## For a future AI maintainer

Read README.md, this document, ROADMAP.md, EVALUATION.md and both skill variants. Evaluate whether the existing protocol actually achieves the founding intent. Challenge assumptions and make evidence-based improvements; do not simply lengthen the prompt or add elaborate process.

Preserve V1 as a comparison baseline in Git history. Prioritise testing actual behaviour across hosts, comparing skill changes against a simple blank-slate prompt, reducing creative anchoring, and measuring whether additional structure genuinely improves outputs. Treat the roadmap as hypotheses, not commitments. Keep host-specific packaging distinct from the portable protocol. If changing the protocol, synchronise both variants and document the change, rationale and verification.

Do not execute an UNSCRIPTED experiment merely because you are maintaining this repository. The project history and documentation are for maintainers, not runtime creative inspiration.

## Open research questions

- Does a structured protocol improve creativity, usefulness and execution over a minimal instruction?
- Does extra reasoning improve idea quality or just polish conventional ideas?
- How much of the outcome is attributable to the model versus the host, tool permissions, available time and randomness?
- Does a separate critic improve the result, or homogenise it?
- How much structure can be removed without losing reliability?
- Can independent reviewers assess differentiation and real utility without rewarding superficial complexity?
- How should results be made comparable without turning the evaluation rubric into a creative constraint?

The long-term objective is to give models room to surprise us, and to learn from the creations they actually deliver.
