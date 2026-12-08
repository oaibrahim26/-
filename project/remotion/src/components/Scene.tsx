import React from 'react';
import {
  AbsoluteFill,
  interpolate,
  useCurrentFrame,
  useVideoConfig,
} from 'remotion';
import type {TimelineChunk} from '../lib/timeline';
import {getPalette} from '../lib/theme';
import {Background} from './Background';
import {KineticText} from './KineticText';
import {Subtitle} from './Subtitle';
import {ChapterCard} from './ChapterCard';

/**
 * Camera movement per storyboard `camera` value.
 * progress: 0..1 across the chunk.
 */
function getCameraTransform(
  camera: string,
  progress: number,
): {scale: number; x: number; y: number} {
  switch (camera) {
    case 'slow_push':
      return {scale: interpolate(progress, [0, 1], [1, 1.12]), x: 0, y: 0};
    case 'zoom_in':
      return {scale: interpolate(progress, [0, 1], [1, 1.25]), x: 0, y: 0};
    case 'zoom_out':
      return {scale: interpolate(progress, [0, 1], [1.25, 1]), x: 0, y: 0};
    case 'pan_left':
      return {
        scale: 1.15,
        x: interpolate(progress, [0, 1], [40, -40]),
        y: 0,
      };
    case 'pan_right':
      return {
        scale: 1.15,
        x: interpolate(progress, [0, 1], [-40, 40]),
        y: 0,
      };
    case 'dolly':
      return {
        scale: interpolate(progress, [0, 1], [1.05, 1.2]),
        x: 0,
        y: interpolate(progress, [0, 1], [12, -12]),
      };
    case 'static':
    default:
      return {scale: 1, x: 0, y: 0};
  }
}

/**
 * One timeline chunk (<=5s per director rules).
 * Layers: Background (visual metaphor) -> camera transform ->
 * KineticText (center) -> Subtitle (bottom) -> ChapterCard overlays.
 */
export const Scene: React.FC<{chunk: TimelineChunk}> = ({chunk}) => {
  const frame = useCurrentFrame();
  const {durationInFrames} = useVideoConfig();
  const palette = getPalette(chunk.emotion);

  const progress = frame / Math.max(1, durationInFrames - 1);
  const cam = getCameraTransform(chunk.camera, progress);

  // Pattern interrupt: quick punch-in at chunk start (every 30s rule)
  const punch = chunk.isPatternInterrupt
    ? interpolate(frame, [0, 10], [1.08, 1], {
        extrapolateLeft: 'clamp',
        extrapolateRight: 'clamp',
      })
    : 1;

  const showChapterStart = chunk.isChapterStart && frame < 45;
  const showChapterEnd = chunk.isChapterEnd && frame > durationInFrames - 45;

  return (
    <AbsoluteFill>
      <div
        style={{
          position: 'absolute',
          inset: 0,
          transform: `scale(${cam.scale * punch}) translate(${cam.x}px, ${cam.y}px)`,
        }}
      >
        <Background emotion={chunk.emotion} />
      </div>

      <AbsoluteFill
        style={{justifyContent: 'center', alignItems: 'center'}}
      >
        <KineticText
          narration={chunk.narration}
          isKeyMessage={chunk.isKeyMessage}
          accent={palette.accent}
        />
      </AbsoluteFill>

      <Subtitle
        narration={chunk.narration}
        isKeyMessage={chunk.isKeyMessage}
        accent={palette.accent}
      />

      {showChapterStart && (
        <ChapterCard
          title={chunk.chapterTitle}
          accent={palette.accent}
          isEndCard={false}
        />
      )}
      {showChapterEnd && (
        <ChapterCard
          title={chunk.chapterTitle}
          accent={palette.accent}
          isEndCard={true}
        />
      )}
    </AbsoluteFill>
  );
};
