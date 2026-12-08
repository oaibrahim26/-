import React from 'react';
import {AbsoluteFill, Sequence} from 'remotion';
import {buildTimeline, FPS} from './lib/timeline';
import {Scene} from './components/Scene';

/**
 * Main composition — renders the full documentary timeline.
 * Each storyboard scene is split into <=5s chunks (director rules)
 * and rendered as a Sequence. Total duration comes from 01-project.json
 * (900s @ 30fps = 27000 frames).
 */
export const HadidVideo: React.FC = () => {
  const chunks = buildTimeline();

  return (
    <AbsoluteFill style={{backgroundColor: '#000000'}}>
      {chunks.map((chunk) => (
        <Sequence
          key={chunk.id}
          name={`${chunk.chapterId}/${chunk.sceneId}/${chunk.id}`}
          from={Math.round(chunk.startSeconds * FPS)}
          durationInFrames={Math.max(
            1,
            Math.round(chunk.durationSeconds * FPS),
          )}
        >
          <Scene chunk={chunk} />
        </Sequence>
      ))}
    </AbsoluteFill>
  );
};
