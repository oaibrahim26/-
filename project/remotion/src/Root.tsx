import React from 'react';
import {Composition} from 'remotion';
import {HadidVideo} from './HadidVideo';
import project from '../../01-project.json';

export const Root: React.FC = () => {
  return (
    <Composition
      id="HadidVideo"
      component={HadidVideo}
      durationInFrames={Math.round(project.duration * project.fps)}
      fps={project.fps}
      width={project.resolution.width}
      height={project.resolution.height}
      defaultProps={{}}
    />
  );
};
