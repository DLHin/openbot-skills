# openbot-skills

A starter pack of OpenBot skills and recommended core external skill packs so new users can get up and running quickly.

## 1. Included Skills (in this repo)

| Skill | Description | Path |
| --- | --- | --- |
| `gemini-web-image-gen` | Generate images using your signed-in Gemini Web subscription (`gemini.google.com`) via `openbot_browser`, save to your OpenBot `Shared` folder, and attach to chat. | [SKILL.md](./gemini-web-image-gen/SKILL.md) |
| `gemini-web-video-gen` | Generate videos using your signed-in Gemini Web (Veo) session (`gemini.google.com`) via `openbot_browser`, save to your OpenBot `Shared` folder, and attach to chat. | [SKILL.md](./gemini-web-video-gen/SKILL.md) |
| `pdf-size-reduction` | Reduce scanned PDFs or photos to a strict file-size limit while preserving page dimensions and image order. | [SKILL.md](./pdf-size-reduction/SKILL.md) |
| `branch-and-worktree-cleanup` | Safely verify and clean up merged Git branches and worktrees (including PRs merged into `preview`), and archive your own abandoned or closed-unmerged branches to a GitHub tag before deleting them, without risking unique commits, untracked work or worktrees in use. | [SKILL.md](./branch-and-worktree-cleanup/SKILL.md) |
| `team` | Spin up a standard OpenBot dev team for a new repo in one go (CTO, Frontend Dev, Backend Dev, Branch Manager, Code Review, optional QA and Prod Tester), with a shared branch/worktree protocol and registry. Replace `<SHARED>` with your own OpenBot `Shared` folder. | [SKILL.md](./team/SKILL.md) |
| `acceptance-test-round` | After changes go live, walk the user through acceptance testing: confirm it is live, prepare test data and roles, write a step-by-step sheet, collect pass/fail, and sort feedback into bugs, tweaks, undecided rules and new requests. | [SKILL.md](./acceptance-test-round/SKILL.md) |
| `first-principles` | Break down a task, requirement or business idea from first principles: fact-check each claim, question each requirement, delete before optimising, test payback assumptions, find the single bottleneck, and set the smallest next step. | [SKILL.md](./first-principles/SKILL.md) |
| `daily-review-feedback-loop` | Daily review coach: recall first, then compare with evidence (chats, git), reflect, agree up to three improvements, and write a Notion-ready Markdown log. Also a mentor mode when stuck. | [SKILL.md](./daily-review-feedback-loop/SKILL.md) |
| `skill-spector` | Security-scan a third-party skill after installing it, using NVIDIA's open-source [SkillSpector](https://github.com/nvidia/skillspector) offline (`--no-llm`); spot-check hits, review script behaviour, and let the user decide keep or remove. | [SKILL.md](./skill-spector/SKILL.md) |
| `issue-backlog-sweep` | Check whether every issue related to a feature is really done: read all open and closed issues in full (not just titles), verify linked PRs are merged, and report status with evidence. | [SKILL.md](./issue-backlog-sweep/SKILL.md) |
| `openbot-file-attachments` | Before attaching a file to an OpenBot message, make sure it sits inside the agent's workspace or the OpenBot `Shared` folder; otherwise copy it there first, to avoid ENOENT errors. | [SKILL.md](./openbot-file-attachments/SKILL.md) |
| `voice-note-transcription-on-mac` | Turn voice messages (WhatsApp and similar) into text. **If you have Gemini, use Gemini first:** Gemini models can listen to voice messages directly, so no separate speech-to-text (STT) model is needed. Without Gemini, or when audio must stay on the device, it transcribes offline on the Mac with a local Whisper model. | [SKILL.md](./voice-note-transcription-on-mac/SKILL.md) |

## 2. Recommended External Core Skills (One-Command Install)

Install these public skill packs alongside this repo to cover planning, research, debugging, coding, and UI polish:

- **Engineering & Thinking Workflow (`mattpocock/skills`)** — includes `grill-me`, `research`, `diagnosing-bugs`, `tdd`, `code-review`, `to-spec`, `to-tickets`, `implement`, `writing-for-agents`, and more:
  ```bash
  npx skills@latest add mattpocock/skills
  ```
- **Frontend Anti-Slop Design (`Leonxlnx/taste-skill`)** — `design-taste-frontend` for clean, production-grade web UI without generic AI templates:
  ```bash
  npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"
  ```
- **Master UI components (`master-co/ui`)** — `master-ui` teaches an agent to build interfaces with [Master UI](https://ui.master.co): native HTML plus CSS classes such as `btn btn-primary`, no React/Vue/Svelte bindings package, and copy-in source (`npx master-ui add <name>`) for stateful patterns. Install the skill from the source repo:
  ```bash
  npx skills add master-co/ui --skill master-ui
  ```
  For a full project setup, give your agent the official installation guide ([ui.master.co/guide/installation.md](https://ui.master.co/guide/installation.md)) and let it ask you the setup choices (stylesheet route, import scope, agent setup, existing components, icons) before it edits anything.

  **When to use it, and when not:**

  | Situation | Use Master UI? |
  | --- | --- |
  | New or personal project with no design system yet | ✓ Good fit: themeable, light/dark via `light-dark()`, small CSS |
  | Existing app with its own brand stylesheet or design tokens | — Skip: class names such as `.btn`, `.card`, `.chip`, `.field`, `.switch` can clash, and unlayered app CSS overrides the library, so styles mix unpredictably |
  | App using Tailwind CSS v4 or styled-components | — Not documented as compatible; test on a branch first |
  | App with its own light/dark toggle | — Integration not documented; precompiled route supports `data-theme` only |

  Tips if you adopt it: pin an exact version (`--save-exact`), because minor releases can change how components look; try it on one small app on a branch first; prefer the precompiled route (`@master/ui/standalone.css`) for a low-risk trial, since the source route also needs Master CSS 2.1.9+ and its Vite or Next.js build plugin.
- **Prompt loosening (`tyjerryhsu1011-droid/loosen`)** — `loosen`, by OKB-Hsu (MIT), rewrites an over-specified prompt into two versions, then stops without running the task: **A** (loosened: goal, context and minimum limits only) and **B** (divergent: asks for 2–3 different directions first). Install the skill from the source repo:
  ```bash
  npx skills add tyjerryhsu1011-droid/loosen --skill loosen
  ```
  Usage: type `/loosen` followed by your draft, pick A or B, add back any hard limits it removed (required tech stack, permissions, compliance, deadlines), then send it to your agent.

  Notes: use it on one-off prompts, not on standing agent rules, because it can strip safety limits. It replies in Traditional Chinese by default. It was written for Antigravity, and `/boost` and `/swarm`, which it mentions, are not included. We scanned commit `3953f5b` (text only, low risk); scan again if the source has changed.

## 3. Quick Setup for New Users

1. **Clone this repository**:
   ```bash
   git clone https://github.com/DLHin/openbot-skills.git
   ```
2. **Copy the skills from this repo** into your OpenBot skills directory:
   - Agent workspace skills: `<AgentWorkspace>/.agents/skills/<skill-name>/SKILL.md`
   - Or user-wide skills: `~/.agents/skills/<skill-name>/SKILL.md`
3. **Install the external core packs** using the `npx skills` commands in Section 2.
4. **First run**: Ask your OpenBot agent to generate an image; it will open `gemini.google.com` and let you sign in once.

## License

MIT — see [LICENSE](./LICENSE).
