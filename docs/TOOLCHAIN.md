# TOOLCHAIN — who/what does which job

Goal: keep the AI engineer's load low. Humans/tools make art and judge feel; the AI wires, tests and ships.

## 1. Division of labour

| Job | Owner | Tool |
|---|---|---|
| Character / UI art | Human + image AI | Gemini (current), Aseprite for cleanup |
| Sprite sheet cut / QC / import | AI | `tools/import_character.py`, `tools/import_ui_pack.py` (PIL) |
| Game code, balance, tests | AI | Claude Code, Playwright |
| Layout mockups | Human | Figma (export PNG into `docs/reference/`) |
| SFX / BGM | Human | jsfxr/BFXR (SFX), Audacity (edit), BandLab/LMMS (music) |
| Audio convert (wav→ogg/mp3) | AI | ffmpeg (in container) |
| Cloud save / accounts | AI | Supabase (connector already attached) |
| Android wrapper, `.aab` | AI prepares, human signs | Capacitor + Gradle; signing key stays on the human's machine |
| Real-device test | Human | phone + Chrome remote debugging |

## 2. Already available in the cloud container (verified)
python3 + Pillow, node 22 + npm, ImageMagick `convert`, ffmpeg, java + gradle, Playwright/Chromium.
Not present: Aseprite, sox, pngquant, optipng, Android SDK/adb (needed only for emulator/real device builds).

## 3. Install on the human's computer (checklist)
Required for the store path:
- [ ] Android Studio (SDK + emulator) — also gives `adb`
- [ ] Node.js LTS, Git
- [ ] Google Play Developer account (one-time fee)
Art / audio (human side):
- [ ] Aseprite (or free LibreSprite)
- [ ] Krita or GIMP
- [ ] Figma (web)
- [ ] Audacity, jsfxr/BFXR
Optional: ComfyUI + Stable Diffusion if the GPU allows (check licence before commercial use).

To let the AI drive CLI tools on that computer: Claude desktop app → Settings → Claude Code → Remote Control → share the project folder. Then the AI requests the connection and the human approves it in the app.

## 4. What the AI can prepare now (no human machine needed)
- PWA: `manifest.json`, service worker, landscape lock, icons (resize with PIL).
- Capacitor project scaffold (`npm`), Android config, splash/icon generation.
- Supabase schema for cloud save (needs human approval before applying to a real project).
- Anonymous playtest telemetry (day played, stage reached, quit point), opt-in.
- Audio pipeline script (ffmpeg → ogg), asset size budget check.

## 5. Not for the AI
- Hand-pixelling final character art; judging if combat "feels" good; signing keys; store payments/accounts; legal (privacy policy, licence of AI-generated art).

## 6. Image-model licence check (before store release)
Record for each source (Gemini etc.): date, tool/version, plan, commercial-use terms link. Keep in `docs/ASSET_INTAKE.md`.
