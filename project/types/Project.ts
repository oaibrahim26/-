export interface Project {
  projectId: string;
  title: string;
  language: string;
  duration: number;
  fps: number;

  resolution: {
    width: number;
    height: number;
  };

  style: string;
}
