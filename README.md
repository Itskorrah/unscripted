# UNSCRIPTED

**What would a model make if nobody gave it an idea?**

Open an empty workspace. Start a fresh session. Run one command.

```text
$unscripted
```

The model finds something worth doing, decides what form it should take and makes it. You get the work itself, a way to use or experience it, and a short account of what the model tried and what remains unproven.

You control access, time, cost and when to stop. You can redirect the run at any point.

## Install

Get the [V2 package](https://github.com/Itskorrah/unscripted/tree/unscripted-v2) **outside** the workspace you intend to use. To clone this version, run the following.

```sh
git clone --branch unscripted-v2 https://github.com/Itskorrah/unscripted.git
cd unscripted
```

Copy just the appropriate `unscripted` folder, including its contents, to the destination below. Check for an existing copy first. Keep the repository, examples and evaluation material out of the creative session.

| Local host | Copy from | Destination | Run |
|---|---|---|---|
| [Codex CLI](https://learn.chatgpt.com/docs/build-skills) | [shared/unscripted](shared/unscripted) | `~/.agents/skills/unscripted` | `$unscripted` |
| [Claude Code](https://code.claude.com/docs/en/skills) | [claude/unscripted](claude/unscripted) | `~/.claude/skills/unscripted` | `/unscripted` |
| [Antigravity](https://antigravity.google/docs/skills/) | [shared/unscripted](shared/unscripted) | `~/.agents/skills/unscripted` | `/unscripted` |

Codex and Antigravity can share the same copy. That location makes the skill visible to both tools. For project-only use, the corresponding roots are `.agents/skills/` and `.claude/skills/`. In our [Codex CLI test](PILOT.md#what-we-verified) the user-level copy loaded on command. The project-only copy appeared in the list but did not load in that test.

<details>
<summary>Copy from PowerShell on Windows</summary>

Run from the clone. Set `$useClaude` to `$true` for Claude Code.

```powershell
$useClaude = $false
$source = if ($useClaude) { './claude/unscripted' } else { './shared/unscripted' }
$parent = if ($useClaude) { "$HOME/.claude/skills" } else { "$HOME/.agents/skills" }
$target = Join-Path $parent 'unscripted'
if (Test-Path -LiteralPath $target) { throw "Already installed at $target. Check it before upgrading." }
New-Item -ItemType Directory -Force -Path $parent -ErrorAction Stop | Out-Null
Copy-Item -Recurse -LiteralPath $source -Destination $target -ErrorAction Stop
```

</details>

No installer, service, API key or runtime library is required by the skill. Your host and the work it creates may have their own requirements.

## Run it

1. Open a dedicated writable folder in a fresh session. Disable personalisation and inherited project context where practical. Choose the model and budget in the host.
2. Invoke the skill by itself. Leave the subject and medium open. Respond to permission prompts as usual.
3. Try the result before reading `UNSCRIPTED.md`. Check what works without the creator there to explain it.

In an occupied folder, the skill asks the model to work in a new subdirectory. With no authorised place to write, it asks for the creation in the reply. For a one-shot comparison, log interruptions and treat follow-up work separately.

**Manual use only.** Codex and Claude Code have explicit invocation controls in their packages. Antigravity can select skills automatically, so the shared text also checks intent. Mentioning a command in a question can load instructions. Loading the instructions alone grants no permission to start.

A skill cannot isolate a machine, erase prior context, raise reasoning limits or guarantee originality. Keep normal sandbox and approval settings. Never give a model extra access just to make the experiment feel more autonomous.

## What changed in V2

[V1](https://github.com/Itskorrah/unscripted/tree/74d6bb17e6b6b9ef020483bf909621cacb19efd1) asked for several candidates, suggested where to look and walked the model through a product development process. V2 removes the suggested minimum, examples, scoring advice and mandatory list of rejected ideas. The shared file went from 1,050 to 357 whitespace-separated words.

One question does most of the work.

> What could make this a poor choice even if it works exactly as intended?

The model can act on the answer while the idea is still cheap to change. It must also try the finished work. These are separate tests. A working result can be a bad idea, and a good idea can fail in use.

The [pilot](PILOT.md) informed the rewrite. It exposed repeated choices even in fresh sessions. It cannot establish that one version is generally more creative. The [evaluation guide](EVALUATION.md) explains how to compare V2, V1 and a minimal instruction without showing the model the review criteria.

## For maintainers

Read the [vision and design decisions](PROJECT_VISION.md) and [open questions](ROADMAP.md). Edit the [shared protocol](shared/unscripted/SKILL.md) and keep the [Claude body](claude/unscripted/SKILL.md) identical. Keep research material outside both installable folders. [Package checks](EVALUATION.md#package-checks) run independently of creative experiments.
