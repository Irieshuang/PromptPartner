<p align="center">
  <img src="assets/banner.png" alt="PromptPartner — From a rough idea to a clear, actionable prompt" width="100%">
</p>

<p align="center">
  <a href="https://github.com/Irieshuang/PromptPartner/actions/workflows/ci.yml"><img src="https://github.com/Irieshuang/PromptPartner/actions/workflows/ci.yml/badge.svg" alt="CI"></a>
  <a href="https://github.com/Irieshuang/PromptPartner/releases"><img src="https://img.shields.io/badge/release-v0.1.0-6d5dfc" alt="Release"></a>
  <a href="pyproject.toml"><img src="https://img.shields.io/badge/python-%3E%3D3.10-3478f6" alt="Python"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2da44e" alt="License"></a>
</p>

<p align="center">
  <strong>Clarify together. Create prompts that truly reflect your intent.</strong><br>
  A domain-agnostic Agent Skill for progressive clarification, separated suggestions, and iterative prompt refinement.
</p>

<p align="center">
  <a href="#installation-and-startup">Install</a> ·
  <a href="#complete-example">Example</a> ·
  <a href="docs/architecture.md">Architecture</a> ·
  <a href="docs/quality.md">Quality</a> ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

---

## Overview

PromptPartner is a domain-agnostic Agent Skill that turns rough ideas into clear, actionable prompts through progressive clarification and iterative refinement. It adapts questions to each task, separates confirmed requirements from AI suggestions, supports multi-turn revisions, and keeps users in control without making decisions for them.

Many people start with only a rough idea:

- “I want to build a website.”
- “I want to write an article.”
- “I want AI to help me learn something.”
- “I want to automate a workflow.”

Simply asking AI to expand these ideas can add features, opinions, workflows, styles, or technical choices that the user never confirmed. PromptPartner instead treats prompt writing as a collaboration:

> **The user makes the decisions. PromptPartner guides, organizes, clarifies, and refines.**

## Core Principles

### Progressive clarification

The number, frequency, and depth of questions adapt to the information provided. Vague ideas begin with high-level decisions; well-defined requests receive only targeted questions; sufficient information leads directly to prompt generation.

### No decisions without user approval

The formal prompt contains only user-stated requirements, accepted or modified suggestions, direction-preserving execution requirements, and explicitly authorized AI defaults. Reasonable guesses are never presented as user requirements.

### Suggestions stay separate

Optional suggestions appear outside the formal prompt and are excluded by default. Silence is not approval. A suggestion enters the prompt only after explicit acceptance or modification.

### Iteration preserves intent

Users can accept, modify, reject, or remove individual items. PromptPartner preserves confirmed requirements and avoids restarting the entire design because of a local change.

### Any domain, including unfamiliar ones

Each task is interpreted through three dimensions:

- **Task action:** creation, transformation, analysis, planning, decision-making, execution, automation, simulation, or a combination.
- **Subject domain:** the actual subject and context, including unfamiliar and interdisciplinary topics.
- **Information completeness:** confirmed requirements, rejected items, and the missing decisions that could materially change the result.

### Task-appropriate role assignment

The formal prompt begins with a suitable role by default. The role establishes an execution perspective; it never replaces concrete requirements or authorizes unconfirmed decisions.

## How It Works

<p align="center">
  <img src="assets/workflow.png" alt="PromptPartner collaborative prompt refinement workflow" width="100%">
</p>

```text
A rough idea
→ Assess information completeness
→ Identify the most consequential ambiguity
→ Ask a focused question or offer a small set of choices
→ Record the user's confirmed decisions
→ Generate the formal prompt
→ Present optional suggestions separately
→ Iterate according to the user's selections
```

The user can stop or redirect the process at any time:

```text
Generate the current version with the information available.
Stop asking questions.
Help me compare these options.
Remove this requirement from the previous version.
```

## Installation and Startup

### Option 1: Install from GitHub

If your AI application supports installing Agent Skills from GitHub, send this instruction in a new conversation:

```text
Install PromptPartner (prompt-partner) from https://github.com/Irieshuang/PromptPartner and start helping me refine a prompt.
```

The actual Skill source is located in [`prompt-partner/`](prompt-partner/).

After startup, begin with a rough idea:

```text
I want to build a game website, but I have not figured out the details yet.
```

### Option 2: Manual installation

For tools that support the shared project-level Skill convention, copy the `prompt-partner/` directory into:

```text
.agents/skills/prompt-partner/
```

Some clients use proprietary or managed Skill directories. Follow the host application's documentation, start a new conversation or refresh the Skill index, and invoke:

```text
Use prompt-partner: I want to design a coffee-tasting event. Help me refine the prompt.
```

### Option 3: File mode

Download [`prompt-partner.zip`](dist/prompt-partner.zip) and provide the actual source files to an AI application that can read them. Ask it to follow `SKILL.md` and the relevant reference files.

A chat model may only follow the instructions temporarily in the current conversation. **This is not equivalent to persistent Skill installation.** Never provide only a directory tree or ask an AI to invent the missing files.

See the [installation and troubleshooting guide](docs/installation.md) for details.

## Complete Example

### 1. Start with a vague idea

**User:**

> I want to build a game website, but I do not know how to write the prompt.

PromptPartner does not immediately add accounts, leaderboards, points, or databases. It first clarifies the type of website:

> A. A single game that visitors can play directly in the browser<br>
> B. A platform containing multiple mini-games<br>
> C. A website featuring game news, reviews, or downloads<br>
> D. I am not sure and would like to compare these options

### 2. Confirm the direction

**User:**

> A. I want to create a relaxing browser game based on switching gravity.

The confirmed requirements are recorded. The next question builds on this direction rather than repeating the website-type question.

### 3. Add specific requirements

**User:**

> Use a 2D side-scrolling format with three short chapters. Do not include death penalties, and support both desktop and mobile controls.

There is now enough information to generate a useful formal prompt.

### 4. Generate the formal prompt

```text
You are a senior indie game designer, visual designer, and front-end engineer.

Design and implement a complete, playable, relaxing browser game. Do not deliver only a promotional page, static interface, or gameplay demonstration.

[Confirmed requirements]

1. Game format
   - Use a 2D side-scrolling format.
   - Allow players to start the game directly in their browser.
   - Use gravity switching as the core gameplay mechanic.

2. Player experience
   - Create a relaxing and comforting atmosphere.
   - Make the controls easy to understand.
   - Avoid creating difficulty through a high failure rate.
   - Do not include death penalties.

3. Content structure
   - Implement three connected short chapters.
   - Allow players to enter the game from a start screen and complete the full chapter progression.
   - Connect tutorials, exploration, and level progression into a complete experience.

4. Controls and devices
   - Support both desktop and mobile controls.
   - Provide clear keyboard instructions for desktop players.
   - Provide recognizable and usable touch controls for mobile players.
   - Prevent browser scrolling and avoid controls obscuring the game scene.

5. Completion checks
   - Ensure every displayed button and feature is functional.
   - Ensure all three chapters can be completed.
   - Test desktop and mobile controls, chapter progression, pause, and restart.
   - Resolve obvious issues before delivery.
```

### 5. Keep optional suggestions outside the prompt

```text
[Optional suggestions — not included in the formal prompt]

1. Would you like to save chapter progress using local storage?
2. Would you like to include ambient music?
```

Neither suggestion becomes a requirement without user approval.

### 6. Iterate according to the user's decision

**User:**

> Accept suggestion 1. Reject suggestion 2. Keep everything else unchanged.

The next version must add local progress saving, exclude ambient music, preserve all previously confirmed requirements, and avoid adding accounts, friends, leaderboards, or payment features without confirmation.

> **AI can help users explore possibilities, but users decide what becomes part of the prompt.**

## Engineering and Quality

The repository includes Python tooling with no third-party runtime dependencies for validation and reproducible packaging:

```bash
python -m pip install .
python -m unittest discover -s tests -t . -v
prompt-partner validate --skill-dir prompt-partner
prompt-partner build --skill-dir prompt-partner --output-dir dist
```

The current version includes 16 unit tests and a GitHub Actions workflow for automated testing, Skill validation, and distribution builds.

The builder uses deterministic file ordering and ZIP metadata. Identical inputs produce identical archives and SHA-256 checksums, and validation failures prevent packaging.

Structural validation and unit tests are not substitutes for cross-model behavioral evaluation. Actual behavior and installation compatibility must be tested separately for each target client.

## Repository Structure

```text
.
├── .github/                  # CI, issue templates, and pull request checks
├── assets/                   # Banner and workflow artwork
├── dist/                     # .skill / .zip archives and SHA256SUMS
├── docs/                     # Architecture, installation, quality, and release guides
├── examples/                 # Quick start, iteration, and unfamiliar-domain examples
├── prompt-partner/           # Actual Agent Skill
│   ├── SKILL.md
│   └── references/
├── scripts/                  # Reproducible artwork generation
├── src/prompt_partner/       # Python validation and packaging toolkit
├── tests/                    # Unit tests
├── pyproject.toml
├── CONTRIBUTING.md
├── SECURITY.md
├── CHANGELOG.md
└── LICENSE
```

## Documentation

- [Installation and troubleshooting](docs/installation.md)
- [Workflow and code architecture](docs/architecture.md)
- [Testing, CI, and quality boundaries](docs/quality.md)
- [Release guide](docs/releasing.md)
- [Quick start](examples/quick-start.md)
- [Suggestion iteration](examples/iteration.md)
- [Unfamiliar domains and combined tasks](examples/unfamiliar-domain.md)

## Contributing and Security

Read [CONTRIBUTING.md](CONTRIBUTING.md) for development commands and review requirements. Security-sensitive reports should follow [SECURITY.md](SECURITY.md) rather than exposing sensitive details in a public issue.

## License

[MIT License](LICENSE) © 2026 PromptPartner contributors
