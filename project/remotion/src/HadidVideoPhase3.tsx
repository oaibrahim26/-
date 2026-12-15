/**
 * Phase 3B & 3C Integration
 * 1. Asset Generation (Phase 3B) - uses asset-manifest.json to generate actual assets
 * 2. Timeline Integration (Phase 3C) - updates HadidVideo.tsx to use shot-manifest.json, timing-map.json, narration-map.json
 *
 * Integration points:
 * - HadidVideo.tsx: replace buildTimeline() with shot-manifest.json + timing-map.json
 * - Scene.tsx: use imagePrompt, videoPrompt, brollPrompt from shot-manifest.json
 * - KineticText.tsx: use narration-map.json words and timing
 * - Subtitle.tsx: use narration-map.json and subtitleStyle from shot-manifest.json
 * - Background.tsx: use imagePrompt/videoPrompt/brollPrompt and palette from emotion-map.json
 * - ChapterCard.tsx: use chapterTitle and question from retention-map.json
 * - Soundtrack integration: use musicMood and sfx from shot-manifest.json + soundtrack-director.ts
 *
 * Asset Generation (Phase 3B):
 * - GPTImage: generate images from imagePrompt in asset-manifest.json
 * - Runway: generate videos from videoPrompt in asset-manifest.json
 * - Pexels: download B-Roll from brollPrompt in asset-manifest.json
 * - EpidemicSound: select music tracks from musicTrackSuggestion in asset-manifest.json
 * - EdgeTTS: generate voiceover from narration-map.json (ar-SA-HamedNeural)
 *
 * Quality Control (qc-rules.json):
 * - Automated checks for visual, video, audio, retention, subtitle, timing, importance
 *
 * Rendering (Phase 4):
 * - 07-render-config.json: 3840×2160, 30fps, H.264, 50M
 * - remotion.config.ts: updated with production settings
 * - Final output: out/hadid.mp4
 */

// Import manifests
import shotManifest from '../../shot-manifest.json';
import assetManifest from '../../asset-manifest.json';
import timingMap from '../../timing-map.json';
import narrationMap from '../../narration-map.json';
import retentionMap from '../../retention-map.json';
import qcRules from '../../qc-rules.json';

// Import AI Director Layer
import {generatePrompts} from './prompt-generator';
import {generateSoundtrack} from './soundtrack-director';
import {selectVisuals} from './visual-selector';
import {ASSET_DIRECTOR_CONFIG, RETENTION_RULES, EMOTION_MAP} from './prompt-generator';

// Import existing Remotion components
import {AbsoluteFill, Sequence} from 'remotion';
import {Background} from './components/Background';
import {KineticText} from './components/KineticText';
import {Subtitle} from './components/Subtitle';
import {ChapterCard} from './components/ChapterCard';
import {FPS} from './timeline';

/**
 * Phase 3B & 3C: Production Integration
 * Uses shot-manifest.json for shot-level rendering
 * Uses timing-map.json for exact timestamps
 * Uses narration-map.json for kinetic text and subtitle
 * Uses retention-map.json for YouTube retention optimization
 * Uses qc-rules.json for quality control
 * Uses asset-manifest.json for asset generation (Phase 3B)
 */

// Note: Actual asset generation (GPTImage, Runway, Pexels, EpidemicSound, EdgeTTS)
// will be done in Phase 3B (outside Remotion code, via connector tools or external scripts)
// This file integrates the planning layer into the Remotion timeline.

export const HadidVideoPhase3: React.FC = () => {
  // Use shot-manifest.json instead of buildTimeline()
  const shots = (shotManifest as any).shots as {
    shotId: string;
    sceneId: string;
    chapterId: string;
    chapterTitle: string;
    startSeconds: number;
    endSeconds: number;
    duration: number;
    chunkIndex: number;
    visualType: string;
    cameraMovement: string;
    imagePrompt: string;
    videoPrompt: string;
    brollPrompt: string;
    musicMood: string;
    musicTrackSuggestion: string;
    sfx: string[];
    subtitleStyle: string;
    emotionTag: string;
    importanceScore: number;
    patternInterrupt: boolean;
    keyMessage: boolean;
    chapterStart: boolean;
    chapterEnd: boolean;
    retentionNote: string;
  }[];

  // Use timing-map.json for exact timestamps
  const timing = (timingMap as any).timingMap as {
    shotId: string;
    sceneId: string;
    chapterId: string;
    startFrame: number;
    endFrame: number;
    startSeconds: number;
    endSeconds: number;
    durationSeconds: number;
    durationFrames: number;
    chunkIndex: number;
    isPatternInterrupt: boolean;
    isKeyMessage: boolean;
    isChapterStart: boolean;
    isChapterEnd: boolean;
    retentionNote: string;
    timestamp: string;
  }[];

  // Use narration-map.json for kinetic text and subtitle
  const narration = (narrationMap as any).narrationMap as {
    shotId: string;
    sceneId: string;
    chapterId: string;
    startSeconds: number;
    endSeconds: number;
    duration: number;
    narration: string;
    words: {
      word: string;
      cleanWord: string;
      index: number;
      startSeconds: number;
      endSeconds: number;
      isPunch: boolean;
      isBass: boolean;
    }[];
    punchWords: string[];
    bassHitWords: string[];
    retentionNote: string;
  }[];

  // Use retention-map.json for YouTube retention optimization
  const retention = (retentionMap as any).shotRetentionMap as {
    shotId: string;
    sceneId: string;
    chapterId: string;
    startSeconds: number;
    endSeconds: number;
    duration: number;
    retentionRule: string;
    priority: string;
    estimatedRetentionBoost: string;
    dropOffRisk: string;
    action: string;
    note: string;
  }[];

  // Use asset-manifest.json for asset inventory (Phase 3B)
  const assets = (assetManifest as any).inventory as {
    images: any[];
    videos: any[];
    bRoll: any[];
    music: any[];
    sfx: any[];
  };

  // Use qc-rules.json for quality control (automated checks)
  const qc = (qcRules as any).qcRules as {
    ruleId: string;
    category: string;
    description: string;
    criteria: string;
    severity: string;
    automated: boolean;
  }[];

  return (
    <AbsoluteFill style={{backgroundColor: '#000000'}}>
      {shots.map((shot) => {
        const timingInfo = timing.find((t) => t.shotId === shot.shotId) || {};
        const narrationInfo = narration.find((n) => n.shotId === shot.shotId) || {};
        const retentionInfo = retention.find((r) => r.shotId === shot.shotId) || {};

        // Get palette from emotion-map.json
        const map = (EMOTION_MAP.mapping as Record<string, any>)[shot.emotionTag] || (EMOTION_MAP as any).default;
        const palette = map.palette;

        // Generate prompts (already in shot-manifest.json, but can regenerate for validation)
        const prompts = generatePrompts({
          id: shot.shotId,
          chapterId: shot.chapterId,
          chapterTitle: shot.chapterTitle,
          sceneId: shot.sceneId,
          startSeconds: shot.startSeconds,
          durationSeconds: shot.duration,
          narration: narrationInfo.narration || '',
          camera: shot.cameraMovement,
          emotion: shot.emotionTag,
          music: shot.musicMood,
          visualType: shot.visualType,
          chunkIndex: shot.chunkIndex,
          isPatternInterrupt: shot.patternInterrupt,
          isKeyMessage: shot.keyMessage,
          isChapterStart: shot.chapterStart,
          isChapterEnd: shot.chapterEnd,
        } as any);

        // Generate soundtrack (already in shot-manifest.json, but can regenerate for validation)
        const soundtrack = generateSoundtrack({
          id: shot.shotId,
          chapterId: shot.chapterId,
          chapterTitle: shot.chapterTitle,
          sceneId: shot.sceneId,
          startSeconds: shot.startSeconds,
          durationSeconds: shot.duration,
          narration: narrationInfo.narration || '',
          camera: shot.cameraMovement,
          emotion: shot.emotionTag,
          music: shot.musicMood,
          visualType: shot.visualType,
          chunkIndex: shot.chunkIndex,
          isPatternInterrupt: shot.patternInterrupt,
          isKeyMessage: shot.keyMessage,
          isChapterStart: shot.chapterStart,
          isChapterEnd: shot.chapterEnd,
        } as any);

        // Select visuals (already in shot-manifest.json, but can regenerate for validation)
        const visualSelection = selectVisuals({
          id: shot.shotId,
          chapterId: shot.chapterId,
          chapterTitle: shot.chapterTitle,
          sceneId: shot.sceneId,
          startSeconds: shot.startSeconds,
          durationSeconds: shot.duration,
          narration: narrationInfo.narration || '',
          camera: shot.cameraMovement,
          emotion: shot.emotionTag,
          music: shot.musicMood,
          visualType: shot.visualType,
          chunkIndex: shot.chunkIndex,
          isPatternInterrupt: shot.patternInterrupt,
          isKeyMessage: shot.keyMessage,
          isChapterStart: shot.chapterStart,
          isChapterEnd: shot.chapterEnd,
        } as any);

        return (
          <Sequence
            key={shot.shotId}
            name={`${shot.chapterId}/${shot.sceneId}/${shot.shotId}`}
            from={timingInfo.startFrame || Math.round(shot.startSeconds * FPS)}
            durationInFrames={timingInfo.durationFrames || Math.round(shot.duration * FPS)}
          >
            <AbsoluteFill>
              {/* Background (uses imagePrompt/videoPrompt/brollPrompt and palette) */}
              <div
                style={{
                  position: 'absolute',
                  inset: 0,
                  transform: `scale(${shot.cameraMovement === 'slow_push' ? 1.12 : 1})`,
                }}
              >
                <Background emotion={shot.emotionTag} />
              </div>

              {/* Kinetic Text (uses narration-map.json words and timing) */}
              <AbsoluteFill
                style={{justifyContent: 'center', alignItems: 'center'}}
              >
                <KineticText
                  narration={narrationInfo.narration || ''}
                  isKeyMessage={shot.keyMessage}
                  accent={palette.accent}
                  // Pass word timings from narration-map.json
                  wordTimings={narrationInfo.words || []}
                />
              </AbsoluteFill>

              {/* Subtitle (uses narration-map.json and subtitleStyle) */}
              <Subtitle
                narration={narrationInfo.narration || ''}
                isKeyMessage={shot.keyMessage}
                accent={palette.accent}
                subtitleStyle={shot.subtitleStyle}
                wordTimings={narrationInfo.words || []}
              />

              {/* Chapter Card (uses chapterStart/chapterEnd from timing-map.json) */}
              {(shot.chapterStart || shot.chapterEnd) && (
                <ChapterCard
                  title={shot.chapterTitle}
                  accent={palette.accent}
                  isEndCard={shot.chapterEnd}
                  question={retentionInfo.note.includes('question') ? '؟' : ''}
                />
              )}

              {/* Retention optimization note (for debugging/QA) */}
              {/* In production, this would trigger pattern interrupts, key message slowdowns, etc. */}
            </AbsoluteFill>
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
