# openbot-skills

A private collection of reusable OpenBot skills for easy onboarding and setup.

## Included Skills

| Skill | Description | Path |
| --- | --- | --- |
| `gemini-web-image-gen` | Generate images using your signed-in Gemini Web subscription (`gemini.google.com`) via `openbot_browser`, save to `Shared`, and attach to chat. | [SKILL.md](./gemini-web-image-gen/SKILL.md) |

## Quick Setup for New Users

1. **Clone this repository** (requires collaborator access):
   ```bash
   git clone https://github.com/DLHin/openbot-skills.git
   ```
2. **Copy the skills you want** into your OpenBot agent's skills folder:
   - Workspace skills: `<AgentWorkspace>/.agents/skills/<skill-name>/SKILL.md`
   - Or shared/user skills: `~/.agents/skills/<skill-name>/SKILL.md`
3. **Check local paths**: If a skill references a Windows path such as `C:\Users\lochu\OpenBot\Shared`, update it to your own `Shared` folder path if needed.
4. **Restart or ask your OpenBot agent** to use the skill (for example, ask it to generate an image; on first run it will open `gemini.google.com` and let you sign in once).
