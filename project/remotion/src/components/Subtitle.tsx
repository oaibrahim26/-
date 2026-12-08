import React from 'react';
import {interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {getWordTimings, getWordsPerSecond} from '../lib/words';
import voiceSync from '../../../06-voice-sync.json';

/**
 * Kinetic subtitle bar (05-editing-rules.json: subtitleStyle "kinetic",
 * 06-voice-sync.json: highlightWords) — full sentence at the bottom
 * with the currently spoken word highlighted.
 */
export const Subtitle: React.FC<{
  narration: string;
  isKeyMessage: boolean;
  accent: string;
}> = ({narration, isKeyMessage, accent}) => {
  const frame = useCurrentFrame();
  const {fps, height} = useVideoConfig();

  const enabled =
    (voiceSync as {subtitle?: {enabled?: boolean}}).subtitle?.enabled ?? true;
  if (!enabled) {
    return null;
  }

  const timings = getWordTimings(narration, getWordsPerSecond(isKeyMessage));
  const currentSeconds = frame / fps;
  const activeIndex = timings.findIndex(
    (t) => currentSeconds >= t.startSeconds && currentSeconds < t.endSeconds,
  );
  const fadeIn = interpolate(frame, [0, 8], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <div
      dir="rtl"
      style={{
        position: 'absolute',
        bottom: height * 0.07,
        left: '50%',
        transform: 'translateX(-50%)',
        maxWidth: '85%',
        padding: '18px 36px',
        borderRadius: 16,
        backgroundColor: 'rgba(0,0,0,0.55)',
        fontFamily: "'Segoe UI', 'Noto Kufi Arabic', sans-serif",
        fontSize: 44,
        fontWeight: 600,
        lineHeight: 1.6,
        textAlign: 'center',
        color: '#e8e8e8',
        opacity: fadeIn,
      }}
    >
      {timings.map((t) => (
        <span
          key={t.index}
          style={{
            color: t.index === activeIndex ? accent : '#e8e8e8',
            fontWeight: t.index === activeIndex ? 800 : 600,
          }}
        >
          {t.word}{' '}
        </span>
      ))}
    </div>
  );
};
