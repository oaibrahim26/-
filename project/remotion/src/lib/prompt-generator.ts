import type {TimelineChunk} from './timeline';
import type {EMOTION_PALETTES} from './theme';
import assetDirectorJson from '../../asset-director.json';
import retentionRulesJson from '../../retention-rules.json';
import emotionMapJson from '../../emotion-map.json';

const assetDirector = assetDirectorJson as any;
const retentionRules = retentionRulesJson as any;
const emotionMap = emotionMapJson as any;

export interface PromptSet {
  chunkId: string;
  emotion: string;
  emotionTag: string;
  visualStrategy: string;
  imagePrompt: string;
  videoPrompt: string;
  bRollPrompt: string;
  musicMood: string;
  sfxRecommendation: string;
  retentionNote: string;
}

export function generatePrompts(chunk: TimelineChunk): PromptSet {
  const map = (emotionMap.mapping as Record<string, any>)[chunk.emotion] || (emotionMap as any).default;
  const retentionRule = (retentionRules.rules as any[]).find(
    (r: any) =>
      (r.id === 'pattern_interrupt' && chunk.isPatternInterrupt) ||
      (r.id === 'key_message_slow_down' && chunk.isKeyMessage) ||
      (r.id === 'chapter_end_question' && chunk.isChapterEnd) ||
      (r.id === 'climax_cut_rate' && ['tension', 'fear', 'anger', 'shock', 'climax'].includes(chunk.emotion)) ||
      (r.id === 'emotion_tagging') ||
      (r.id === 'visual_strategy')
  );

  const imagePrompt = `Dark Documentary style, ${map.visualStrategy}, ${chunk.camera} perspective, ${chunk.narration.substring(0, 50)}..., emotion: ${map.emotionTag}, palette: ${map.palette.from} to ${map.palette.to}, accent: ${map.palette.accent}, 4K, cinematic lighting, James Jani aesthetic --ar 16:9`;
  const videoPrompt = `Cinematic motion: ${chunk.camera}, ${map.visualStrategy}, ${chunk.narration.substring(0, 30)}..., emotion: ${map.emotionTag}, duration: ${chunk.durationSeconds.toFixed(1)}s, ${retentionRule?.action || ''}, 4K, 30fps, Dark Documentary`;
  const bRollPrompt = `B-Roll for ${chunk.emotion} scene: ${map.visualStrategy}, ${chunk.narration.substring(0, 20)}..., atmosphere: ${map.musicMood}, 4K, slow motion`;

  const musicMood = map.musicMood;
  const sfxRecommendation = map.sfx + (chunk.isPatternInterrupt ? ' + camera_punch' : '') + (chunk.isKeyMessage ? ' + word_highlight' : '');
  const retentionNote = retentionRule
    ? `Rule: ${retentionRule.id} — ${retentionRule.action} (priority: ${retentionRule.priority})`
    : 'Standard flow';

  return {
    chunkId: chunk.id,
    emotion: chunk.emotion,
    emotionTag: map.emotionTag,
    visualStrategy: map.visualStrategy,
    imagePrompt,
    videoPrompt,
    bRollPrompt,
    musicMood,
    sfxRecommendation,
    retentionNote,
  };
}

export function generateAllPrompts(chunks: TimelineChunk[]): PromptSet[] {
  return chunks.map(generatePrompts);
}

export const ASSET_DIRECTOR_CONFIG = assetDirector;
export const RETENTION_RULES = retentionRules;
export const EMOTION_MAP = emotionMap;
