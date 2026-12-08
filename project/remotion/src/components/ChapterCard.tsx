import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame} from 'remotion';

/**
 * Chapter title card (shown at chapter start) and chapter-end question card
 * (director rule: alwaysEndChapterWithQuestion).
 * Tip: add a per-chapter `question` field to 02-storyboard.json and render it here.
 */
export const ChapterCard: React.FC<{
  title: string;
  accent: string;
  isEndCard: boolean;
}> = ({title, accent, isEndCard}) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame, [0, 12], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const scale = interpolate(frame, [0, 20], [0.92, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        justifyContent: 'center',
        alignItems: 'center',
        backgroundColor: 'rgba(0,0,0,0.45)',
        opacity,
      }}
    >
      <div
        dir="rtl"
        style={{
          transform: `scale(${scale})`,
          textAlign: 'center',
          fontFamily: "'Segoe UI', 'Noto Kufi Arabic', sans-serif",
        }}
      >
        <div
          style={{
            fontSize: 34,
            letterSpacing: 6,
            color: accent,
            fontWeight: 700,
            marginBottom: 24,
          }}
        >
          {isEndCard ? '؟' : 'الفصل'}
        </div>
        <div
          style={{
            fontSize: 110,
            fontWeight: 900,
            color: '#ffffff',
            textShadow: '0 6px 32px rgba(0,0,0,0.9)',
            maxWidth: '80%',
          }}
        >
          {title}
          {isEndCard ? '؟' : ''}
        </div>
      </div>
    </AbsoluteFill>
  );
};
