export interface Scene {
  id: string;
  start: number;
  duration: number;
  narration: string;
  visualType: string;
  camera: string;
  music: string;
  emotion: string;
}

export interface Chapter {
  id: string;
  title: string;
  start: number;
  end: number;
  scenes: Scene[];
}

export interface Storyboard {
  chapters: Chapter[];
}
