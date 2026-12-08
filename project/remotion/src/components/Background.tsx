import React from 'react';
import {AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig} from 'remotion';
import {getPalette} from '../lib/theme';

/**
 * Dark Documentary background — cinematic gradient + slow-moving
 * abstract visual-metaphor shapes (director rule: useVisualMetaphors).
 * Replace with generated AI video / stock footage per scene when assets exist.
 */
export const Background: React.FC<{emotion: string}> = ({emotion}) => {
  const frame = useCurrentFrame();
  const {durationInFrames, width, height} = useVideoConfig();
  const palette = getPalette(emotion);

  const progress = frame / Math.max(1, durationInFrames);
  const driftX = interpolate(progress, [0, 1], [-60, 60]);
  const driftY = interpolate(progress, [0, 1], [40, -40]);
  const pulse = 1 + 0.06 * Math.sin((frame / 30) * Math.PI * 2);

  return (
    <AbsoluteFill>
      <AbsoluteFill
        style={{
          background: `linear-gradient(160deg, ${palette.from} 0%, ${palette.to} 100%)`,
        }}
      />
      {/* Visual metaphor: slow abstract orbs */}
      <div
        style={{
          position: 'absolute',
          width: width * 0.55,
          height: width * 0.55,
          borderRadius: '50%',
          left: width * 0.55 + driftX,
          top: height * 0.1 + driftY,
          background: `radial-gradient(circle, ${palette.accent}33 0%, transparent 70%)`,
          transform: `scale(${pulse})`,
        }}
      />
      <div
        style={{
          position: 'absolute',
          width: width * 0.4,
          height: width * 0.4,
          borderRadius: '50%',
          left: width * 0.05 - driftX,
          top: height * 0.55 - driftY,
          background: `radial-gradient(circle, ${palette.accent}22 0%, transparent 70%)`,
        }}
      />
      {/* Cinematic vignette */}
      <AbsoluteFill
        style={{
          background:
            'radial-gradient(ellipse at center, transparent 55%, rgba(0,0,0,0.65) 100%)',
        }}
      />
    </AbsoluteFill>
  );
};
