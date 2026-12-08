/**
 * Dark Documentary theme — emotion-based color grading.
 * Maps each scene emotion (from 02-storyboard.json) to a cinematic palette.
 */

export interface EmotionPalette {
  from: string;
  to: string;
  accent: string;
  danger?: string;
}

export const EMOTION_PALETTES: Record<string, EmotionPalette> = {
  curiosity: {from: '#0a1628', to: '#123a5c', accent: '#4fc3f7'},
  tension: {from: '#1a0505', to: '#4a0e0e', accent: '#ff5252'},
  fear: {from: '#0d0d1a', to: '#2a1a3a', accent: '#b388ff'},
  hope: {from: '#1a1205', to: '#4a320e', accent: '#ffb74d'},
  sadness: {from: '#0a0a14', to: '#1e2a4a', accent: '#90caf9'},
  anger: {from: '#140505', to: '#3a0a0a', accent: '#ff7043'},
  shock: {from: '#050a14', to: '#0e2a4a', accent: '#4dd0e1'},
  calm: {from: '#0a1410', to: '#14342a', accent: '#81c784'},
};

export const DEFAULT_PALETTE: EmotionPalette = {
  from: '#0a0a0a',
  to: '#1c1c1c',
  accent: '#ffffff',
};

export function getPalette(emotion: string): EmotionPalette {
  return EMOTION_PALETTES[emotion] ?? DEFAULT_PALETTE;
}

export const DANGER_COLOR = '#ff1744';
