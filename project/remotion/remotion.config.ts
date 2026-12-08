import {Config} from '@remotion/cli/config';

// Values mirror ../07-render-config.json (render section)
Config.setVideoImageFormat('jpeg');
Config.setOverwriteOutput(true);
Config.setChromiumOpenGlRenderer('angle');
// Config.setConcurrency(0.5); // 0.5 not allowed; Remotion expects integer. We'll leave default.
