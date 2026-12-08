import type {TimelineChunk} from './timeline';
import {generatePrompts} from './prompt-generator';
import {SoundtrackRecommendation} from './soundtrack-director';
import emotionMapJson from '../../emotion-map.json';
import assetDirectorJson from '../../asset-director.json';

const emotionMap = emotionMapJson as any;
const assetDirector = assetDirectorJson as any;

export interface VisualSelection {
  chunkId: string;
  emotion: string;
  emotionTag: string;
  visualStrategy: string;
  imagePrompt: string;
  videoPrompt: string;
  bRollPrompt: string;
  cameraMovement: string;
  palette: { from: string; to: string; accent: string };
  retentionNote: string;
  soundtrack: SoundtrackRecommendation;
}

export function selectVisuals(chunk: TimelineChunk): VisualSelection {
  const prompts = generatePrompts(chunk);
  const soundtrack = generateSoundtrack(chunk);
  const map = (emotionMap.mapping as Record<string, any>)[chunk.emotion] || (emotionMap as any).default;

  return {
    chunkId: chunk.id,
    emotion: chunk.emotion,
    emotionTag: prompts.emotionTag,
    visualStrategy: prompts.visualStrategy,
    imagePrompt: prompts.imagePrompt,
    videoPrompt: prompts.videoPrompt,
    bRollPrompt: prompts.bRollPrompt,
    cameraMovement: chunk.camera,
    palette: map.palette,
    retentionNote: prompts.retentionNote,
    soundtrack,
  };
}

export function selectAllVisuals(chunks: TimelineChunk[]): VisualSelection[] {
  return chunks.map(selectVisuals);
}

export const DIRECTOR_CONFIG = assetDirector;
