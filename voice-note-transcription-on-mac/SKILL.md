---
name: Voice note transcription on Mac
description: Turn voice messages (WhatsApp and similar) into text for an AI
  assistant. If Gemini is available, use Gemini first, because Gemini models can
  listen to audio directly and need no separate speech-to-text (STT) model. Only
  when Gemini is not available, or the audio must stay on the device, transcribe
  offline on the Mac with a local Whisper model.
---

## Choose the route first

**Recommended: use Gemini if you have it.** Gemini models accept audio as input, so they can listen to the voice message, transcribe it and answer questions about it. You do not need to install or run an STT model.

| Situation | Route |
| --- | --- |
| Gemini is available (the agent runs on Gemini, or you have Gemini API or Gemini app access) and the audio may be sent to Google | **A. Gemini** |
| No Gemini access | **B. Local STT** |
| The audio must stay on the device (confidential, or policy forbids cloud upload) | **B. Local STT** |

Gemini is a cloud service: the recording leaves the computer. For work recordings, use only an account and service that the organization has approved. If you are not sure that upload is allowed, ask the user or use route B.

## Route A: Gemini

1. Give the original audio file to Gemini. If the chat tool does not pass audio through to the model, send the file with the Gemini API or upload it in the Gemini app.
2. Ask for a transcript that keeps the original language mix, does not translate, and marks unclear words.
3. If the format is rejected, convert it first: `afconvert -f WAVE -d LEI16@16000 -c 1 IN.ogg OUT.wav` (built into macOS). WhatsApp voice notes are normally Opus audio in an OGG file. Check the current formats and size limits in the [Gemini audio documentation](https://ai.google.dev/gemini-api/docs/audio).
4. Continue with "Read back and confirm" below.

## Route B: local STT on the Mac

1. **Check the environment.** Run `/usr/bin/python3 --version`, and look for a Whisper model in sherpa-onnx format that is already on the Mac. Reuse it if there is one.
2. **Get a model if there is none.** Tell the user the source and size first, then download a Whisper model from the official [sherpa-onnx model releases](https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models), such as `sherpa-onnx-whisper-turbo`. The folder needs an encoder, a decoder and a tokens file.
3. **Create an isolated environment** in the agent's own folder:
   ```bash
   /usr/bin/python3 -m venv venv
   ./venv/bin/pip install --only-binary=:all: sherpa-onnx soundfile numpy
   ```
   `--only-binary` avoids a source build, which often fails.
4. **Convert only if needed.** The script reads WAV and OGG/Opus directly, so ffmpeg is not required. If a file fails to open, convert it with the built-in macOS tool: `afconvert -f WAVE -d LEI16@16000 -c 1 IN.ogg OUT.wav`.
5. **Transcribe** with the script next to this file:
   ```bash
   ./venv/bin/python transcribe.py --model-dir <MODEL_FOLDER> --lang auto IN.ogg
   ```
   It prints one line of text per file. Keep `--lang auto`: in our use, forcing Cantonese caused repeated words.
6. **Tell the user about the delay.** The first run can take 30 seconds or more while the model loads. Do not ask the user to send the message again, or it will be processed twice.

## Read back and confirm (both routes)

- Reply first with "This is what I heard: ...".
- Fix names from context with a short word list (places, products). Keep customer data out of the list.
- For a simple lookup, go ahead. If the message contains an amount, quantity or date, or asks to assign work or change data, wait for the user's clear confirmation.
- If something is unclear, mark it or ask the user to repeat it. Do not guess.

## Test before turning on automatic transcription

- Try a short recording with known content and let the user check the output.
- Then test the full flow with a new voice message: transcript, read-back, confirmation and reply.

## Rules

- Keep the original language mix. Do not translate unless asked.
- Do not put local paths, keys or recordings in outgoing messages, or send them to a service the user has not approved.
- Say whether accuracy was checked or is only an estimate.
- Do not claim that a model can listen to audio unless its current documentation says so.
