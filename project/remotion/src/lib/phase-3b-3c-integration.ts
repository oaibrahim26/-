/**
 * Phase 3B: Asset Generation Instructions
 *
 * Using asset-manifest.json, generate actual assets via connector tools:
 *
 * 1. Images (GPTImage):
 *    - assetId: img-001, img-002
 *    - prompt: from asset-manifest.json
 *    - provider: GPTImage
 *    - status: planned -> generated
 *    - save to: project/assets/images/
 *
 * 2. Videos (Runway):
 *    - assetId: vid-001, vid-002
 *    - prompt: from asset-manifest.json
 *    - provider: Runway
 *    - status: planned -> generated
 *    - save to: project/assets/videos/
 *
 * 3. B-Roll (Pexels):
 *    - assetId: broll-001, broll-002
 *    - prompt: from asset-manifest.json
 *    - provider: Pexels
 *    - status: planned -> downloaded
 *    - save to: project/assets/broll/
 *
 * 4. Music (EpidemicSound):
 *    - assetId: music-001, music-002
 *    - mood: from asset-manifest.json
 *    - trackSuggestion: from asset-manifest.json
 *    - provider: EpidemicSound
 *    - status: planned -> selected
 *    - save to: project/assets/music/
 *
 * 5. SFX (Custom):
 *    - assetId: sfx-001, sfx-002
 *    - recommendation: from asset-manifest.json
 *    - provider: Custom
 *    - status: planned -> generated
 *    - save to: project/assets/sfx/
 *
 * 6. Voiceover (EdgeTTS):
 *    - narration-map.json words
 *    - provider: EdgeTTS (ar-SA-HamedNeural)
 *    - status: planned -> generated
 *    - save to: project/assets/voice/
 *
 * Quality Control (qc-rules.json):
 * - Run automated checks after generation
 * - Update asset-manifest.json status from "planned" to "generated" or "downloaded"
 *
 * Integration (Phase 3C):
 * - Update HadidVideoPhase3.tsx to use generated assets (paths from asset-manifest.json)
 * - Update timing-map.json with actual render times
 * - Update retention-map.json with actual retention metrics (after preview)
 *
 * Rendering (Phase 4):
 * - npx remotion render HadidVideoPhase3 out/hadid.mp4
 * - Config: 3840×2160, 30fps, H.264, 50M (07-render-config.json)
 */

export const PHASE_3B_3C_SUMMARY = {
  phase3b: {
    status: "planned",
    description: "Asset Generation (GPTImage, Runway, Pexels, EpidemicSound, EdgeTTS)",
    assetsToGenerate: 10, // 2 images + 2 videos + 2 B-Roll + 2 music + 2 SFX
    estimatedCost: "2.22",
    providerList: ["GPTImage", "Runway", "Pexels", "EpidemicSound", "EdgeTTS"]
  },
  phase3c: {
    status: "planned",
    description: "Timeline Integration (HadidVideoPhase3.tsx)",
    integrationPoints: 6, // Background, KineticText, Subtitle, ChapterCard, Soundtrack, Retention
    qcRules: 7, // visual, video, audio, retention, subtitle, timing, importance
    outputFile: "out/hadid.mp4"
  },
  metadata: {
    projectId: "focus_stolen",
    generatedAt: "2026-12-08T05:35:00Z",
    planningLayer: "Phase 3A",
    directorLayer: "Phase 2"
  }
};
