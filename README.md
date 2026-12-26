# UNSCRIPTED v1.0

**Intelligence without a creative brief.**

No assigned problem. No prescribed solution. No predetermined outcome.

UNSCRIPTED is a portable, manually invoked Agent Skill for blank-slate creative experiments. Instead of asking an AI to implement a human's idea, give it an empty workspace and let it discover, select, design, build, critique and deliver something it judges worth creating.

```
$unscripted
```

The human supplies the environment and resources, not the creative direction. The agent owns the idea and execution decisions, not control over the human's machine.

## Why this exists

Most agent workflows start with a human-specified objective, domain, technology or design. Even broad brainstorming can be anchored by the operator's preferences. UNSCRIPTED deliberately removes that starting point to explore what different models produce when creative authorship is delegated to them.

The original experiment began with one AI independently choosing a product idea and authoring a build brief for another AI. That led to a more ambitious question: what if the same portable skill could ask any capable agent to originate and execute an entire project without a creative brief?

This is both a creative tool and a potential research instrument. The output might be software, a library, a game, an educational artifact, a simulation, or a form of invention we have not anticipated. No category is privileged.

## What happens on invocation

1. **Discover:** explore distinct opportunities without drawing on the operator's personal interests or earlier projects.
2. **Research:** investigate problems, existing solutions, close substitutes and evidence where tools permit.
3. **Decide:** select an idea independently, challenge assumptions, and pivot if evidence warrants it.
4. **Design:** determine the name, audience, medium, architecture, aesthetics and scope.
5. **Execute:** build a usable artifact rather than stopping at a proposal.
6. **Challenge:** verify the core, inspect the result, and correct important weaknesses.
7. **Deliver:** leave the artifact, usage instructions and an honest decision and verification record.

This is a flexible protocol, not a prescribed product pipeline. It must not make all agents produce the same kind of thing. A small finished invention is preferable to an ambitious unfinished one.

## Install

Clone or download this repository:

```sh
git clone https://github.com/Itskorrah/unscripted.git
```

Copy the entire appropriate `unscripted` folder into your host's skills directory (create the parent folder if needed). Do not overwrite an existing skill without checking it.

| Host | Source folder | Expected installed file | Invocation |
|---|---|---|---|
| Codex | `shared/unscripted` | `~/.agents/skills/unscripted/SKILL.md` | `$unscripted` |
| Claude Code | `claude/unscripted` | `~/.claude/skills/unscripted/SKILL.md` | `/unscripted` |
| Google Antigravity | `shared/unscripted` | `~/.agents/skills/unscripted/SKILL.md` | `/unscripted` |

On Windows, `~` refers to your user profile directory (usually `C:\Users\YourName`). For example, run these PowerShell commands from the cloned repository, selecting only the command for your host:

```powershell
# Codex / Antigravity
New-Item -ItemType Directory -Force "$HOME/.agents/skills" | Out-Null
Copy-Item -Recurse ./shared/unscripted "$HOME/.agents/skills/"

# Claude Code
New-Item -ItemType Directory -Force "$HOME/.claude/skills" | Out-Null
Copy-Item -Recurse ./claude/unscripted "$HOME/.claude/skills/"
```

Check that the destination does not already exist before copying. Restart or refresh the agent if the skill is not visible. Project-local alternatives are `.agents/skills/` for Codex and Antigravity and `.claude/skills/` for Claude Code. Use only one copy per host unless you deliberately want a project override.

The Claude variant disables implicit model invocation via native frontmatter; Codex uses `agents/openai.yaml`. Antigravity relies on the explicit-only description; this is guidance, not an enforcement guarantee. Host paths and commands are intended configurations, not live-tested integrations; consult current host documentation if discovery differs.

No runtime dependencies, executable installer, external service or API key are required by the skill itself. Projects created by the agent may have their own dependencies.

## Run your first experiment

1. Open a new, empty, writable workspace dedicated to the experiment. Do not open your home directory or an unrelated repository.
2. Start a fresh session with the desired model. Choose the available reasoning effort and budget in the host UI.
3. Invoke the skill with no arguments. Do not provide a topic, example, creative brief or preferred stack.
4. Review permission prompts normally; decline access or external actions you do not want. You can stop the run at any time.
5. Inspect the artifact and its `UNSCRIPTED.md` record.

For a one-shot experiment, do not give implementation feedback mid-run. If the agent reaches its limits, record that as an outcome. Subsequent improvement rounds are separate experiments.

## Design principles

- **Creative independence:** no user preference mining, predefined domain or required technology.
- **No sycophancy:** choose what seems genuinely worthwhile, not what the operator will likely praise.
- **No imposed persona:** let the model's own judgement emerge rather than impersonating a founder or genius.
- **Evidence over hype:** distinguish genuine differentiation from unsupported novelty claims.
- **Execution over proposals:** deliver a demonstrably usable result when resources permit.
- **Self-correction:** discard weak ideas, test actual behaviour and disclose failures.
- **Voluntary delegation:** user instructions, safety rules, permissions and stop requests remain authoritative.

## What you receive

The generated project should contain its artifact, necessary source files, usage instructions and an `UNSCRIPTED.md` containing the opportunity, alternative candidates, decision rationale, evidence and uncertainty, completion criteria, actual verification results and limitations. This is a concise decision record, not a private chain-of-thought transcript.

## Compare agents

Run identical skill versions in separate, equally provisioned empty workspaces. Keep network access, tool permissions, usage/time limits and reasoning effort as comparable as possible. Do not show agents one another's ideas before their initial run. Record interventions and repeat trials; a single result reflects the model, harness, randomness and resources, not just model capability.

Score actual artifacts after the fact using [EVALUATION.md](EVALUATION.md). The evaluation is intentionally separate from the model-facing protocol to reduce creative anchoring.

## Repository layout

```text
README.md
EVALUATION.md
PROJECT_VISION.md
ROADMAP.md
shared/
  unscripted/
    SKILL.md
    agents/
      openai.yaml
claude/
  unscripted/
    SKILL.md
```

- [Shared skill](shared/unscripted/SKILL.md): portable core.
- [Claude variant](claude/unscripted/SKILL.md): same protocol with explicit-only invocation metadata.
- [Codex metadata](shared/unscripted/agents/openai.yaml): invocation and UI configuration.
- [Project vision](PROJECT_VISION.md): founding intent, principles and handover context for future developers.
- [Roadmap](ROADMAP.md): optional research directions and validation priorities, not implemented features.

## Status and limitations

V1 is a lightweight instruction-based skill. The original package structure and configuration were checked, but the skill has not yet been executed in the three target hosts. No marketplace plugin, automated benchmark runner or external service is included.

A skill is instructions, not a sandbox or a new independent AI. It cannot override host rules, force maximum reasoning, erase training or context biases, guarantee novelty, or prevent the operator from changing direction. Research, execution and file access depend on host capabilities. Identical prompts may yield different results. Do not grant broad filesystem access, credentials or automatic external side effects just to maximise autonomy.

## Host documentation

- [Agent Skills standard](https://agentskills.io/)
- [Codex](https://learn.chatgpt.com/docs/build-skills)
- [Claude Code](https://code.claude.com/docs/en/skills)
- [Antigravity](https://antigravity.google/docs/skills/)
