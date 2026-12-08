import type {TimelineChunk} from './timeline';
import {generatePrompts} from './prompt-generator';
import emotionMapJson from '../../emotion-map.json';
import assetDirectorJson from '../../asset-director.json';

const emotionMap = emotionMapJson as any;
const assetDirector = assetDirectorJson as any;

export interface SoundtrackRecommendation {
  chunkId: string;
  musicMood: string;
  musicTrackSuggestion: string;
  sfxRecommendations: string[];
  voiceSyncIntegration: {
    punchWordsTiming: number[];
    bassHitWordsTiming: number[];
  };
  retentionOptimization: string;
}

export function generateSoundtrack(chunk: TimelineChunk): SoundtrackRecommendation {
  const map = (emotionMap.mapping as Record<string, any>)[chunk.emotion] || (emotionMap as any).default;
  const prompts = generatePrompts(chunk);

  const musicTrackSuggestion = `${map.musicMood}_hadid_documentary_${chunk.emotion}`;
  const sfxRecommendations = [
    map.sfxRecommendation,
    chunk.isPatternInterrupt ? 'camera_punch_30s_interrupt' : '',
    chunk.isKeyMessage ? 'word_highlight_punch' : '',
    chunk.isChapterEnd ? 'chapter_end_transition_question' : '',
  ].filter(Boolean);

  const voiceSync = (chunk as any).voiceSync || {
    punchWordsTiming: [],
    bassHitWordsTiming: [],
  };

  const retentionOptimization = prompts.retentionNote;

  return {
    chunkId: chunk.id,
    musicMood: musicMood,
    musicTrackSuggestion: musicTrackSuggestion,
    sfxRecommendations: sfxRecommendations,
    voiceSyncIntegration: voiceSync,
    retentionOptimization: retentionOptimization,
  };
}

export function generateAllSoundtracks(chunks: TimelineChunk[]): SoundtrackRecommendation[] {
  return chunks.map(generateSoundtrack);
}

export const DIRECTOR_CONFIG = assetDirector;
