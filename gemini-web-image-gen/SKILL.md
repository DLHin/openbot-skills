---
name: gemini-web-image-gen
description: Generate images using the user's Gemini web subscription via openbot_browser before falling back to built-in image tools, and save downloaded images to the Shared folder. Use whenever the user asks to generate, create, or draw an image.
example-prompt: 幫我生成一張極簡風格嘅咖啡店海報圖片
---

# Gemini Web Image Generation

Generate images through the user's signed-in Gemini web session (`gemini.google.com`) using `openbot_browser`, save the output to your OpenBot `Shared` folder (for example `<OpenBotSharedDir>`, typically `~/OpenBot/Shared` or `%USERPROFILE%\OpenBot\Shared`), and attach the result for the user.

## Priority

- Always try Gemini web first for image generation requests.
- Fall back to built-in `generate_image` only if Gemini web is blocked, fails repeatedly, or the user explicitly requests another tool.

## Workflow

1. **Check or open Gemini tab**
   - Call `openbot_browser.list_tabs` to look for an existing `gemini.google.com` tab.
   - If none exists, call `openbot_browser.open` with `https://gemini.google.com/app`.

2. **Verify sign-in**
   - Call `openbot_browser.snapshot` to check the page state.
   - If the page is signed out or shows a sign-in prompt, call `openbot_browser.request_takeover` and wait for the user to sign in. (In a routine run, report that sign-in is required instead of requesting takeover.) Never ask for passwords or codes in chat.

3. **Submit image prompt**
   - Start a new chat if the current tab contains unrelated conversation history.
   - Write a clear image-generation prompt (e.g., explicitly asking Gemini to generate/create an image with the requested subject, style, mood, and composition).
   - Enter the prompt in the Gemini composer and submit it.

4. **Wait for completion and download**
   - Wait for the image generation to complete using `openbot_browser.wait_for` and/or `openbot_browser.snapshot` until the generated image and its download control appear.
   - Click the image's download button in the Gemini UI to save the image.

5. **Move to Shared and verify**
   - Locate the newly downloaded image file and move or copy it to your OpenBot `Shared` folder (`<OpenBotSharedDir>`) with a clear, descriptive filename (for example, `gemini-<topic>-YYYYMMDD-HHMMSS.png`), unless the user specified another path.
   - Verify the destination file exists and is non-empty.
   - Call `openbot.attach_files_to_response` with the final file path when replying to the user.

6. **Keep session ready**
   - Leave the Gemini tab open so future requests can reuse the signed-in session, unless open tabs approach the browser limit.

## Constraints

- Use only `openbot_browser` tools; do not use external browser automation or scripts.
- If Gemini refuses the prompt or fails to generate an image, report the actual page message instead of retrying blindly or fabricating a result.
