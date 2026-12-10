# gemini-web-image-gen

An OpenBot skill that generates images using your signed-in **Google Gemini** web subscription (`gemini.google.com`) via `openbot_browser`, saves the downloaded image to the `Shared` folder, and attaches it to the chat response.

## How it works

1. Checks for an existing `gemini.google.com` tab in `openbot_browser` (or opens one).
2. Verifies you are signed in (uses `request_takeover` on first run so you can sign in once; the session stays open across turns).
3. Submits your image prompt to Gemini Web and waits for generation to finish.
4. Clicks the full-size download button, moves the image to your OpenBot `Shared` folder, and attaches it to the reply.
5. Falls back to built-in `generate_image` only if Gemini Web is blocked or fails repeatedly.

## Installation for other OpenBot users

1. Clone or download `SKILL.md` into your OpenBot agent's skills directory (for example, `<AgentWorkspace>/.agents/skills/gemini-web-image-gen/SKILL.md`), or install it via OpenBot's local skill tools.
2. Update the `Shared` folder path in `SKILL.md` if your OpenBot `Shared` folder is at a different path (for example, `C:\Users\<your-username>\OpenBot\Shared`).
3. Ask your OpenBot agent to generate an image and sign in to `gemini.google.com` on the first run if prompted.
