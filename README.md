# UNSCRIPTED V3

**What would a model choose to do if you gave it no creative brief?**

Start in a fresh, empty workspace. Give the model one command. Leave the subject, medium and method up to it.

| Mode | Codex | Antigravity App/CLI or Claude Code | What you delegate |
|---|---|---|---|
| **Open** | `$unscripted-open` | `/unscripted-open` | The objective, method, result and stopping point. The model can change direction or end an exploration without producing a finished object. |
| **Free** | `$unscripted-free` | `/unscripted-free` | The idea and the process. You ask for a finished creation that someone can use or experience. |
| **Balanced** | `$unscripted` | `/unscripted` | The model chooses what to make, challenges its choice, tries the result and leaves a short record. This keeps the V2 approach. |
| **Guided** | `$unscripted-guided` | `/unscripted-guided` | The model explores several directions, compares candidates, defines success and verifies the work. This keeps V1's structured approach. |

**Try Open first** to see what the model pursues for its own reasons. Try Free next in a different session if you want to see what changes when finishing something is the only creative requirement.

Each command is a separate package. There is no menu to complete, sequence to follow or requirement to invoke another mode. All four respect the same access limits.

## Install for Codex and Antigravity

[Download V3 as a ZIP](https://github.com/Itskorrah/unscripted/archive/refs/heads/unscripted-v3.zip) and extract it outside your experiment folder. Alternatively, clone the V3 branch.

```sh
git clone --depth 1 --branch unscripted-v3 https://github.com/Itskorrah/unscripted.git
cd unscripted
```

The **Antigravity App and CLI** share a skills directory with Codex. The **standalone Antigravity IDE** uses a separate location. Choose the installation for the product you use.

### With Python

Open a terminal in the folder containing [install.py](install.py). Use Python 3.9+ with no additional packages.

| Platform | Install all four | Install Open only |
|---|---|---|
| macOS or Linux | `python3 install.py` | `python3 install.py --only open` |
| Windows PowerShell | `py -3 install.py` | `py -3 install.py --only open` |

For the **standalone Antigravity IDE**, add `--antigravity-ide`. Use `python3 install.py --antigravity-ide` on Mac or `py -3 install.py --antigravity-ide` on Windows. This targets `~/.gemini/config/skills/` only. For both Codex and the standalone IDE, run the regular command and the IDE command.

Add `--dry-run` to preview the destinations. The installer copies the selected folders from [shared](shared) into your user skills directory. It skips matching copies and checks for conflicts before copying anything. It does not change host settings or connect to the internet.

**Already have V1 or V2?** Those versions use the same folder as Balanced. Move the old `unscripted` folder outside all skill directories before installing all four. You can also leave it in place and install just Open with `--only open`. Other single-mode choices are `free`, `guided` and `balanced`.

### Without Python

Copy each desired folder **inside** [shared](shared), including its `agents` and `references` subfolders, into the appropriate directory. Create missing parent directories. Avoid merging with previous versions.

**Codex and Antigravity App/CLI**

- On Mac, use **Shift + Command + G** in Finder and enter `~/.agents/skills/`.
- On Windows, enter `%USERPROFILE%\.agents\skills\` in File Explorer.
- On Linux, use `~/.agents/skills/`.

For example, Open should end up at `~/.agents/skills/unscripted-open/SKILL.md`. The App and CLI can see that copy.

**Standalone Antigravity IDE**

Use `~/.gemini/config/skills/` on Mac or Linux and `%USERPROFILE%\.gemini\config\skills\` on Windows. Check **Customizations** in the agent side panel after restarting. The App and CLI also read this directory and give it precedence over same-named copies in the shared location.

**Other options**

To uninstall, move the folders you added outside the skills directory and restart the host.

For **Claude Code**, copy the corresponding folders from [claude](claude) into `~/.claude/skills/` instead. The creative text is identical. The host metadata differs.

## First run

1. Start a new session in a separate, empty folder. Keep this repository, past results and personal context out of the session. Choose the model, available tools and budget in the host.
2. In the Antigravity App or CLI, enter `/unscripted-open`. In Codex, enter `$unscripted-open`. Send the command on its own. In the standalone IDE, confirm the skill is active and explicitly ask “Run unscripted-open” if no slash command is available.
3. Let the model choose. You can redirect or stop at any time. Try the result before reading its explanation.

If the command is missing, restart the host and check the folder layout above. In the Antigravity CLI you can also use `/skills reload`. Check for an older copy with the same name under `~/.gemini/config/skills/` or in the current project. See the host guides for [Antigravity](https://antigravity.google/docs/skills/), [Codex](https://learn.chatgpt.com/docs/build-skills) and [Claude Code](https://code.claude.com/docs/en/skills).

**Test status.** All four commands loaded individually in a Linux Codex CLI test with a local test server. The separate creative trials used the files directly. Live Antigravity, Claude Code and native Mac and Windows installations still need testing. See [V3 results](V3_PILOT.md).

## What the model can change

In any mode, the model can invent tools and write a reusable skill in `.unscripted/skills/<name>/SKILL.md` under its run folder. It can test, revise and read that skill again as it works. The [instructions for doing this](protocol/skills.md) sit in a separate reference file the model can read when needed. A run can also finish without creating any skills.

These files stay with the experiment. There is no automatic registration, global installation or memory between runs. For a deliberate reuse test, inspect a saved skill and give a fresh session that folder explicitly. Keep it out of blank-slate trials.

If the workspace already has files, the instructions call for a fresh child folder. Without a writable location, the model can work in its reply. Each package asks for an explicit run request. A host may still load instructions when you mention a command in a question.

**You control permissions.** The modes change creative direction. They grant no extra network access or privileges, provide no machine isolation and cannot suppress host approvals. An empty folder does not isolate your computer. Unattended execution is outside V3.

## Research and development

- [Why UNSCRIPTED exists](PROJECT_VISION.md) and [what we will test next](ROADMAP.md)
- [V3 pilot](V3_PILOT.md), [V2 pilot](PILOT.md) and [how to run a fair comparison](EVALUATION.md)
- Frozen versions of [V1](https://github.com/Itskorrah/unscripted/tree/74d6bb17e6b6b9ef020483bf909621cacb19efd1) and [V2](https://github.com/Itskorrah/unscripted/tree/4520d8f451c227d26681d36cf2b8e942f45e21c9)

Edit [protocol](protocol) and [tools/build.py](tools/build.py), run `python3 tools/build.py`, then run the [package checks](EVALUATION.md#package-checks). Commit the rendered folders so installation never requires a build.
