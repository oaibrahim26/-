import React from 'react';
import {interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {getWordTimings, getWordsPerSecond} from '../lib/words';
import {DANGER_COLOR} from '../lib/theme';
import voiceSync from '../../../06-voice-sync.json';

/**
 * Kinetic text — words appear one by one (director rule: kineticTextForKeywords).
 *  - cameraPunchWords (06-voice-sync.json) pop in accent color + scale
 *  - bassHitWords hit in danger color
 *  - key messages render slower (slowDownBeforeKeyMessage)
 */
export const KineticText: React.FC<{
  narration: string;
  isKeyMessage: boolean;
  accent: string;
}> = ({narration, isKeyMessage, accent}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();

  const punchWords: string[] =
    (voiceSync as {sync?: {cameraPunchWords?: string[]}}).sync?.cameraPunchWords ?? [];
  const bassWords: string[] =
    (voiceSync as {sync?: {bassHitWords?: string[]}}).sync?.bassHitWords ?? [];

  const timings = getWordTimings(narration, getWordsPerSecond(isKeyMessage));

  return (
    <div
      dir="rtl"
      style={{
        display: 'flex',
        flexWrap: 'wrap',
        justifyContent: 'center',
        alignItems: 'center',
        gap: '0.35em 0.5em',
        maxWidth: '80%',
        fontFamily: "'Segoe UI', 'Noto Kufi Arabic', sans-serif",
        fontWeight: 800,
        fontSize: 92,
        lineHeight: 1.5,
        textAlign: 'center',
        color: '#ffffff',
        textShadow: '0 4px 24px rgba(0,0,0,0.8)',
      }}
    >
      {timings.map((t) => {
        const localFrame = frame - t.startSeconds * fps;
        const opacity = interpolate(localFrame, [0, 6], [0, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        const isPunch = punchWords.includes(t.cleanWord);
        const isBass = bassWords.includes(t.cleanWord);
        const scale = interpolate(localFrame, [0, 12], [isPunch ? 0.4 : 0.7, 1], {
          extrapolateLeft: 'clamp',
          extrapolateRight: 'clamp',
        });
        const color = isBass ? DANGER_COLOR : isPunch ? accent : '#ffffff';

        return (
          <span
            key={t.index}
            style={{
              opacity,
              transform: `scale(${scale})`,
              display: 'inline-block',
              color,
            }}
          >
            {t.word}
          </span>
        );
      })}
    </div>
  );
};
