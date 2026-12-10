# openbot-skills

A private starter pack of OpenBot skills and recommended core external skill packs so new users can get up and running quickly with ~80%+ of the same workflow.

## 1. Included Skills (in this repo)

| Skill | Description | Path |
| --- | --- | --- |
| `gemini-web-image-gen` | Generate images using your signed-in Gemini Web subscription (`gemini.google.com`) via `openbot_browser`, save to `Shared`, and attach to chat. | [SKILL.md](./gemini-web-image-gen/SKILL.md) |
| `pdf-size-reduction` | Reduce scanned PDFs or photos to a strict file-size limit while preserving page dimensions and image order. | [SKILL.md](./pdf-size-reduction/SKILL.md) |
| `branch-and-worktree-cleanup` | Safely verify and clean up merged Git branches and worktrees without risking unmerged commits or untracked work. | [SKILL.md](./branch-and-worktree-cleanup/SKILL.md) |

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

## 3. Quick Setup for New Users

1. **Clone this repository** (requires collaborator access):
   ```bash
   git clone https://github.com/DLHin/openbot-skills.git
   ```
2. **Copy the skills from this repo** into your OpenBot skills directory:
   - Agent workspace skills: `<AgentWorkspace>/.agents/skills/<skill-name>/SKILL.md`
   - Or user-wide skills: `~/.agents/skills/<skill-name>/SKILL.md`
3. **Install the external core packs** using the `npx skills` commands in Section 2.
4. **Update local paths if needed**: In `gemini-web-image-gen/SKILL.md`, update `C:\Users\lochu\OpenBot\Shared` to your own OpenBot `Shared` folder path if your Windows username differs.
5. **First run**: Ask your OpenBot agent to generate an image; it will open `gemini.google.com` and let you sign in once.
