# Hadid — Remotion Project

Remotion project for the Hadid documentary **«كيف سُرقت قدرتك على التركيز»**
(projectId: `focus_stolen`, 900s @ 30fps, 3840×2160, Dark Documentary).

## Structure

```
remotion/
├── package.json
├── tsconfig.json
├── remotion.config.ts        # render settings (mirrors ../07-render-config.json)
└── src/
    ├── index.ts              # registerRoot
    ├── Root.tsx              # Composition (duration/fps/resolution from ../01-project.json)
    ├── HadidVideo.tsx        # main timeline — one <Sequence> per chunk
    ├── lib/
    │   ├── timeline.ts       # storyboard -> chunks (applies director rules)
    │   ├── theme.ts          # emotion-based Dark Documentary palettes
    │   └── words.ts          # kinetic word timing (voice-sync)
    └── components/
        ├── Scene.tsx         # camera movement + layer stack
        ├── Background.tsx    # gradient + visual-metaphor shapes + vignette
        ├── KineticText.tsx   # word-by-word kinetic text, punch/bass words
        ├── Subtitle.tsx      # kinetic subtitle bar with active-word highlight
        └── ChapterCard.tsx   # chapter title + end-of-chapter question card
```

## How the config files map to code

| File | Used by |
|---|---|
| `../01-project.json` | `Root.tsx` (duration, fps, resolution), `timeline.ts` (fps) |
| `../02-storyboard.json` | `timeline.ts` → chapters/scenes → chunks |
| `../03-director-rules.json` | `timeline.ts` (5s max visual, 30s pattern interrupt, climax cut rate, slow-down, chapter-end question) |
| `../04-assets-config.json` | Asset providers (GPTImage/Runway/EdgeTTS/Pexels/EpidemicSound) — wire generated media into `Background.tsx` |
| `../05-editing-rules.json` | `Subtitle.tsx` (kinetic style), `Scene.tsx` (punch-in on pattern interrupts) |
| `../06-voice-sync.json` | `KineticText.tsx` + `Subtitle.tsx` (punch words, bass-hit words, highlight) |
| `../07-render-config.json` | `remotion.config.ts` + render command |

## Run

```bash
npm install
npm start        # Remotion Studio (preview)
npm run still    # render frame 0 to out/still.png
npm run render   # render full video to out/hadid.mp4
npm run lint     # type-check
```

## Next steps

1. Generate AI video / images per scene (Runway / GPTImage) and swap them into
   `Background.tsx` (currently stylized visual-metaphor placeholders).
2. Add EdgeTTS voiceover (`ar-SA-HamedNeural`) and sync `words.ts` timing to
   real word timestamps.
3. Add EpidemicSound music track, switching per chapter
   (`chapterMusicSwitch: true` in editing rules).
4. Add a `question` field per chapter in `02-storyboard.json` and render it in
   `ChapterCard.tsx` (alwaysEndChapterWithQuestion).
