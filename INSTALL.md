# Agent Installation Guide

These are instructions for an **AI agent or agentic harness** installing the
Architecture Frontload Skill Pack (`arch-frontload`) and its companion skills and
plugins.

Read this file end to end before running anything. The installation has a
mandatory permission gate in Step 1. Do not install the pack or any dependency
until the user has explicitly approved the plan.

---

## 0. What this repository is

This repository is a **skills pack**, not a standalone application. It ships:

| Part | What it is | Hard requirement |
| --- | --- | --- |
| `skills/arch-router` | Routes a session to the next stage | Yes |
| `skills/arch-frame` | Bounds the engagement and produces `00-frame.md` | Yes |
| `skills/arch-drivers` | Produces measurable quality-attribute scenarios and drivers | Yes |
| `skills/arch-shapes` | Generates and compares structurally distinct options | Yes |
| `skills/arch-stack` | Produces a dated technology evidence ledger and ADRs | Yes |
| `skills/arch-decide` | Produces traceability and `ARCH-CONTEXT.md` | Yes |
| `skills/arch-review` | Fresh-context decision review lenses | Yes |
| `skills/doc-coherence` | Fresh-context argument-coherence audit | Yes |
| `skills/_shared/` | Schemas, workspace convention, and Python scripts | Yes — must travel with the skills |

The stage skills reference `../_shared` contracts and scripts. **Copy or link
the whole `skills/` tree, including `_shared/`.** Installing one skill folder
alone breaks the pack.

### Runtime requirements

- Python 3.10 or newer (standard library only; no `pip install` needed).
- A harness that can load `SKILL.md` skills.
- A harness that can create fresh-context read-only sub-agents for `arch-review`
  and `doc-coherence`. If it cannot, those skills stop and say so; they do not
  fake a fresh-context review.
- Network access only for the dependency installs the user approves. The pack
  itself has no build step and no package dependencies.

### Companion skills and plugins

This pack composes with existing skills rather than reimplementing them. It has
inline fallbacks when a companion is missing, but the user gets the full
workflow only when the companions are installed.

| Dependency | Skills used | Why this pack needs them | Install scope |
| --- | --- | --- | --- |
| [`mattpocock/skills`](https://github.com/mattpocock/skills) | `grilling`, `domain-modeling`, `research`, `to-questionnaire`, `prototype`, `wayfinder`, `to-spec`, `to-tickets`, `grill-with-docs` | Interviewing, glossary/ADR conventions, cited research, stakeholder questionnaires, uncertainty retirement, multi-session maps, downstream spec/ticket handoff | **Recommended**; without them the stage skills use their inline fallbacks |
| [Google Elephant-Goldfish Model (EGM)](https://github.com/google/elephant-goldfish-model) | `egm-review-loop`, `egm-review`, `egm-comprehension`, `egm-style`, `egm-brainstorm`, `egm-draft` (plus EGM reviewer personas and standards) | Fresh-context Goldfish review engine, document-quality lenses, feature-scoped redirect, downstream implementation design | **Recommended**; without it `arch-review` falls back to direct fresh-context sub-agents and `egm-*` steps are skipped |
| [GitHub Spec Kit](https://github.com/github/spec-kit) | `plan` | Optional downstream consumer of `ARCH-CONTEXT.md` | **Optional**; install only if the user uses Spec Kit |

**EGM must be installed as the complete plugin.** Its skills read `agents/` and
`resources/document_standards/` at run time. Do not install EGM by copying only
its `skills/` directory.

---

## 1. Bootstrap: inspect, summarise, and ask permission

This step is mandatory. Do not skip it and do not run any install command before
the user answers.

### 1.1 Inspect the environment (read-only)

Determine, without modifying anything:

1. **Where this pack lives.** If you already have a local checkout, use its
   path. Otherwise plan to clone it after approval.
2. **Which harness you are running in** (OpenCode, Claude Code, Codex, another
   skills-capable harness) and which skills directory it reads.
   Common locations:
   - OpenCode: `~/.agents/skills/` (this pack's default; use the harness's
     configured skill path if different)
   - Claude Code: `~/.claude/skills/` or project `.claude/skills/`
   - Codex / other harnesses: their documented skills directory, or a plugin
     install
3. **What is already installed.** List existing skill folders in the target
   directory and check whether any of this pack's skills or dependencies are
   already present. Never silently overwrite an existing skill; report a
   collision and ask how to proceed.
4. **Which companions are available** (`grilling`, `egm-review-loop`, and the
   others in the table above). Report which are present and which are missing.

### 1.2 Present the installation plan

Summarise the plan to the user in plain language before asking. Use this shape:

```markdown
## Proposed installation

**Core — Architecture Frontload Skill Pack**
- Source: https://github.com/szmerming/software_architect_skills
  (or local checkout: <path>)
- Destination: <detected skills directory>
- Installs: arch-router, arch-frame, arch-drivers, arch-shapes, arch-stack,
  arch-decide, arch-review, doc-coherence, and _shared/ (schemas + scripts)
- Requires: Python 3.10+, harness with fresh-context subagents

**Dependency 1 — mattpocock/skills (recommended)**
- Source: https://github.com/mattpocock/skills
- Installs: grilling, domain-modeling, research, to-questionnaire, prototype,
  wayfinder, to-spec, to-tickets, grill-with-docs (or the full plugin set)
- Install method: <exact command for this harness>

**Dependency 2 — Elephant-Goldfish Model plugin (recommended)**
- Source: https://github.com/google/elephant-goldfish-model
- Installs: complete EGM plugin (skills, reviewer agents, standards)
- Install method: <exact command for this harness>
- Note: <experimental adapter / version requirement, if applicable>

**Optional — GitHub Spec Kit**
- Source: https://github.com/github/spec-kit
- Installs: only if you use Spec Kit `plan` downstream

**What will not change**
- No project source files or existing architecture artifacts
- No global shell configuration or credentials
- No existing skill folders will be overwritten

**Permission**
Reply "yes" to install the core pack and both dependencies, "core only" to
install just this pack, or tell me which pieces to skip.
```

If some pieces are already installed, mark them "already present — will leave
unchanged" and ask whether to update them. If the harness cannot run a
dependency's installer, say so and explain the fallback instead of pretending
it was installed.

### 1.3 Wait for explicit permission

- Proceed only on an explicit affirmative ("yes", "install all", "go ahead",
  "core only").
- If the user says install core only, skip both companion installs and state
  that fallbacks will be used.
- If the user declines or asks a question, answer and wait. Do not install
  anything in the meantime.
- Record the user's choice so the final report matches what was approved.

---

## 2. Install the core pack (after approval)

### 2.1 Get the repository

If a local checkout is available, use its absolute path. Otherwise clone it:

```bash
git clone https://github.com/szmerming/software_architect_skills.git /tmp/software_architect_skills
```

Then set:

```bash
PACK_SRC=/path/to/software_architect_skills   # or /tmp/software_architect_skills
SKILLS_DEST=~/.agents/skills                  # replace with the detected harness skills dir
```

### 2.2 Install the whole `skills/` tree

Copy everything under `skills/` into the skills directory. This includes
`_shared/`, even though `_shared` has no `SKILL.md`.

```bash
mkdir -p "$SKILLS_DEST"
cp -R "$PACK_SRC/skills/." "$SKILLS_DEST/"
```

If the user prefers live links for development, link each top-level folder
instead of copying:

```bash
mkdir -p "$SKILLS_DEST"
for d in "$PACK_SRC"/skills/*/; do
  ln -sfn "$d" "$SKILLS_DEST/$(basename "$d")"
done
```

Before copying, check whether `$SKILLS_DEST/_shared` already exists. If it does
and belongs to another pack, stop and ask the user how to resolve the collision.

### 2.3 Harness notes

- **OpenCode:** `~/.agents/skills/` is the default used by this pack. Start a
  new session after installation so the skills are discovered.
- **Claude Code:** use `~/.claude/skills/` or `.claude/skills/` in the project.
  Start a new session or reload.
- **Codex or another harness:** use the harness's documented skills directory,
  or package this repository as a skill source. If the harness rejects unknown
  frontmatter keys, note that some skills carry `disable-model-invocation` and
  `metadata`; remove those keys only in the installed copy if the harness
  refuses them, and tell the user you did so.

Do not edit the source repository to work around a harness quirk.

---

## 3. Install companion skills (only if approved)

### 3.1 mattpocock/skills

Use the official installer for the harness. Pick one path, not several (running
two installers gives duplicate skills).

- **Claude Code:**
  ```bash
  claude plugin install mattpocock-skills@claude-plugins-official
  ```
- **Codex:**
  ```bash
  codex plugin marketplace add mattpocock/skills
  codex plugin add mattpocock-skills@mattpocock
  ```
- **GitHub Copilot CLI / VS Code:**
  ```bash
  copilot plugin marketplace add mattpocock/skills
  copilot plugin install mattpocock-skills@mattpocock
  ```
- **Gemini CLI:**
  ```bash
  gemini skills install https://github.com/mattpocock/skills.git --path skills/engineering
  gemini skills install https://github.com/mattpocock/skills.git --path skills/productivity
  ```
- **OpenCode / Cursor / other skills-capable agents:**
  ```bash
  npx skills@latest add mattpocock/skills -a opencode
  ```
  Omit `-a <agent>` to choose interactively, or substitute the agent name.
  When prompted, install the whole set or at least: `grilling`,
  `grill-with-docs`, `domain-modeling`, `research`, `to-questionnaire`,
  `prototype`, `wayfinder`, `to-spec`, `to-tickets`.

If the installer is unavailable, clone `https://github.com/mattpocock/skills`
and copy the required skill folders into `$SKILLS_DEST`, preserving each
skill's directory as a unit. Tell the user which skills were installed and
which were skipped. Do not run `/setup-matt-pocock-skills` unprompted; it writes
per-repository configuration and is a separate user choice.

### 3.2 Elephant-Goldfish Model (EGM)

Install the **complete plugin** for the harness. Pick one path.

- **Claude Code:**
  ```bash
  claude plugin marketplace add google/elephant-goldfish-model
  claude plugin install egm@egm
  ```
- **Codex CLI:**
  ```bash
  codex plugin marketplace add google/elephant-goldfish-model
  codex plugin add egm@egm
  ```
- **Antigravity CLI:**
  ```bash
  agy plugin install https://github.com/google/elephant-goldfish-model
  ```
- **OpenCode:** EGM ships an experimental adapter targeting OpenCode 1.18.29.
  Follow its OpenCode adapter documentation in the EGM repository:
  ```bash
  git clone https://github.com/google/elephant-goldfish-model.git /tmp/elephant-goldfish-model
  cd /tmp/elephant-goldfish-model
  python3 adapters/opencode/install.py /absolute/egm-opencode-candidate
  ```
  Inspect the generated configuration and version requirement before using it.
  If the harness does not match the adapter's supported version, do not force
  it: install EGM in a supported harness or skip EGM and use `arch-review`'s
  direct fresh-context sub-agent fallback.

Never copy only `EGM/skills/`. The skills resolve files in `agents/` and
`resources/` relative to the full plugin. After installing, start a new session
so the plugin and reviewer personas register.

### 3.3 GitHub Spec Kit (optional)

Install only if the user explicitly asked for the downstream Spec Kit handoff.
Follow the current instructions in `github/spec-kit` for the harness (for
example, installing `specify-cli` with `uv`). Do not add it as a surprise.

---

## 4. Verify the installation

Run read-only checks and report their results:

```bash
test -f "$SKILLS_DEST/arch-router/SKILL.md"
test -f "$SKILLS_DEST/arch-frame/SKILL.md"
test -f "$SKILLS_DEST/_shared/scripts/arch_lint.py"
python3 "$SKILLS_DEST/_shared/scripts/new_workspace.py" --help
python3 "$SKILLS_DEST/_shared/scripts/arch_lint.py" --help
python3 "$SKILLS_DEST/_shared/scripts/argument_lint.py" --help
```

If you used a local checkout, also run the pack's seeded-defect suites from the
repository root (they use temporary directories and do not modify the
checkout):

```bash
python3 tests/seeded_defects.py
python3 tests/coherence_defects.py
```

For dependencies, verify what the harness exposes rather than assuming:

- `mattpocock/skills`: confirm the installed skills include at least `grilling`,
  `domain-modeling`, and `research`.
- EGM: confirm `egm-review-loop`, `egm-review`, and `egm-draft` are visible and
  that the reviewer personas (for example `egm-comprehension`) are registered.
  If the harness reports EGM as experimental or unsupported, record that
  limitation instead of claiming success.
- Spec Kit (if installed): confirm the `specify` CLI or `/plan` command answers.

Do not claim a skill is available based only on a directory existing; check
what the harness loaded if it exposes a skill list or diagnostics command.

---

## 5. Report and hand off

When installation finishes, report:

1. **Core pack** — installed version/commit (if known) and destination.
2. **Companion skills/plugins** — installed, already present, skipped, or
   failed, with the reason for each.
3. **Verification** — the checks that passed and any failed or unverified.
4. **Next step** — start a new harness session (required for discovery), then
   read `USER_GUIDE.md` or start with `arch-router` / `arch-frame`.

Do not scaffold an architecture workspace or start an architecture engagement
unless the user asks. Installation ends with the verification report.

### Minimal next-session prompt for the user

```text
Use the arch-router skill to tell me what to do next for a new
architecture engagement. Read USER_GUIDE.md if you need the workflow.
```

---

## Guardrails for the installing agent

- **Permission first.** No clone into a permanent location, no skill install,
  no plugin install, and no config change before explicit approval.
- **Install whole trees.** Never install a single stage skill without `_shared`;
  never install EGM skills without the full plugin.
- **Do not clobber.** Leave existing skills and project files untouched unless
  the user approves replacing them.
- **Be honest about failure.** If an installer is unavailable, fail, or is
  unsupported by the harness, report it and use the documented fallback; do
  not simulate an install.
- **No unrelated setup.** Do not run project setup skills, write `AGENTS.md`,
  create repositories, or push anything.
- **Pin when possible.** Prefer a released plugin or a named commit when
  installing for a team; record what was installed so the result is
  reproducible.
