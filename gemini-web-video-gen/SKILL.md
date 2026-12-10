---
name: gemini-web-video-gen
description: Generate videos using Gemini Web (Veo) via openbot_browser. Always clarifies the video concept, duration, aspect ratio, and reference media before generating, then downloads the result to the Shared folder. Use whenever the user asks to generate, create, or animate a video with Gemini or Veo.
example-prompt: 幫我用 Gemini Veo 生成一條單板滑雪刻滑嘅短片
---

# Gemini Web Video Generation (Veo)

Generate videos through the user's signed-in Gemini web session (`gemini.google.com`) using `openbot_browser`, save the output to your OpenBot `Shared` folder (`<OpenBotSharedDir>`, typically `~/OpenBot/Shared` or `%USERPROFILE%\OpenBot\Shared`), and attach the video for the user.

## Priority

- Always use Gemini Web (`gemini.google.com`, Veo / Create video) first for video generation requests unless the user explicitly asks for another tool.
- Fall back to built-in `generate_video` only if Gemini Web is blocked, unavailable, or fails repeatedly.

## Workflow

1. **Clarify requirements before generating**
   - Before opening or submitting anything to Gemini, check what the user has already specified and ask for any missing essentials using `openbot.ask_user` (1 to 3 short questions):
     1. **What to generate**: Subject, action/motion, setting, camera movement, and visual style (realistic, cinematic, anime, etc.).
     2. **Duration**: Target length (note that a single Veo clip in Gemini Web is typically a short ~5 to 8 second clip; if the user wants a longer video, confirm whether to generate a single highlight clip or plan multiple scenes).
     3. **Aspect ratio, audio, and reference image**: Landscape (`16:9`) vs. portrait (`9:16`), whether sound/dialogue or a specific style is needed, and whether to animate a starting reference image.
   - Only skip questions for details the user already gave clearly.

2. **Check or open Gemini tab and enable Video (Veo)**
   - Call `openbot_browser.list_tabs` to look for an existing `gemini.google.com` tab; if none exists, open `https://gemini.google.com/app` (check any saved site memory for the preferred Google account).
   - Call `openbot_browser.snapshot` to verify sign-in. If signed out, call `openbot_browser.request_takeover` and wait for the user to sign in (in a routine run, report that sign-in is required instead). Never ask for passwords or codes in chat.
   - Start a new chat if needed, open the tools menu (`上載同工具` / tools) and select **Create video** (`製作影片`). Dismiss any first-time intro modal (`試用` / Try) if shown.
   - Configure the requested aspect ratio (`16:9` or `9:16`), format/style preset, and upload any reference image if the user provided one.

3. **Submit prompt and wait for completion**
   - Craft a clear video prompt describing the subject, motion, camera angle/movement, lighting, and mood (plus requested duration/pacing).
   - Submit the prompt and wait for Veo generation to finish using `openbot_browser.wait_for` and/or `openbot_browser.snapshot` (video generation typically takes 1 to 3 minutes; check patiently without duplicate submissions).

4. **Download, move to Shared, and verify**
   - Click the video's download button in the Gemini UI to save the `.mp4` file.
   - Locate the newly downloaded video file, move or copy it to your OpenBot `Shared` folder (`<OpenBotSharedDir>`) with a descriptive filename (for example, `gemini-veo-<topic>-YYYYMMDD-HHMMSS.mp4`), and verify it exists and is non-empty.
   - Call `openbot.attach_files_to_response` with the final file path when replying to the user.

5. **Keep session ready**
   - Leave the Gemini tab open so future requests can reuse the signed-in session, unless open tabs approach the browser limit.

## Constraints

- Never start video generation before confirming what to generate, target duration, and key format details that the user has not yet provided.
- Use only `openbot_browser` tools; do not use external browser automation or scripts.
- If Gemini refuses the prompt or hits a quota/duration limit, report the actual page message instead of retrying blindly or fabricating a result.
