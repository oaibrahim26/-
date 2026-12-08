/**
 * Timeline builder — converts 02-storyboard.json into renderable chunks
 * while applying 03-director-rules.json:
 *  - neverKeepVisualMoreThan5Seconds  -> split scenes into <=5s chunks
 *  - patternInterruptEvery30Seconds   -> flag chunks crossing a 30s boundary
 *  - increaseCutRateAtClimax          -> 3s chunks for high-intensity emotions
 *  - slowDownBeforeKeyMessage         -> flag chunks containing punch words
 *  - alwaysEndChapterWithQuestion     -> flag last chunk of each chapter
 */

import storyboard from '../../../02-storyboard.json';
import voiceSync from '../../../06-voice-sync.json';
import project from '../../../01-project.json';

export interface TimelineChunk {
  id: string;
  chapterId: string;
  chapterTitle: string;
  sceneId: string;
  startSeconds: number;
  durationSeconds: number;
  narration: string;
  camera: string;
  emotion: string;
  music: string;
  visualType: string;
  chunkIndex: number;
  isPatternInterrupt: boolean;
  isKeyMessage: boolean;
  isChapterStart: boolean;
  isChapterEnd: boolean;
}

const MAX_VISUAL_SECONDS = 5;
const CLIMAX_MAX_VISUAL_SECONDS = 3;
const PATTERN_INTERRUPT_EVERY_SECONDS = 30;

const HIGH_INTENSITY_EMOTIONS = ['tension', 'fear', 'anger', 'shock', 'climax'];

const PUNCH_WORDS: string[] =
  (voiceSync as {sync?: {cameraPunchWords?: string[]}}).sync?.cameraPunchWords ??
  [];

function containsPunchWord(narration: string): boolean {
  return PUNCH_WORDS.some((w) => narration.includes(w));
}

export function buildTimeline(): TimelineChunk[] {
  const chunks: TimelineChunk[] = [];
  let chunkCounter = 0;

  for (const chapter of storyboard.chapters) {
    const scenes = [...chapter.scenes].sort((a, b) => a.start - b.start);

    scenes.forEach((scene, sceneIndex) => {
      const isLastScene = sceneIndex === scenes.length - 1;
      const maxChunk = HIGH_INTENSITY_EMOTIONS.includes(scene.emotion)
        ? CLIMAX_MAX_VISUAL_SECONDS
        : MAX_VISUAL_SECONDS;
      const chunkCount = Math.max(
        1,
        Math.ceil(scene.duration / maxChunk),
      );
      const chunkDuration = scene.duration / chunkCount;

      for (let i = 0; i < chunkCount; i++) {
        const startSeconds = scene.start + i * chunkDuration;
        const endSeconds = startSeconds + chunkDuration;
        const crossesBoundary =
          Math.floor(endSeconds / PATTERN_INTERRUPT_EVERY_SECONDS) >
          Math.floor(startSeconds / PATTERN_INTERRUPT_EVERY_SECONDS);

        chunks.push({
          id: `chunk-${String(chunkCounter).padStart(3, '0')}`,
          chapterId: chapter.id,
          chapterTitle: chapter.title,
          sceneId: scene.id,
          startSeconds,
          durationSeconds: chunkDuration,
          narration: scene.narration,
          camera: scene.camera,
          emotion: scene.emotion,
          music: scene.music,
          visualType: scene.visualType,
          chunkIndex: chunkCounter,
          isPatternInterrupt: crossesBoundary && startSeconds > 0,
          isKeyMessage: containsPunchWord(scene.narration),
          isChapterStart: sceneIndex === 0 && i === 0,
          isChapterEnd: isLastScene && i === chunkCount - 1,
        });
        chunkCounter++;
      }
    });
  }

  return chunks;
}

export const FPS = project.fps;
