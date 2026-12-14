// Every episode renders at this size and frame rate. Vertical first: Shorts, Reels, TikTok.
export const STUDIO = {
  fps: 30,
  width: 1080,
  height: 1920,
  titleFont: null as null | { family: string; file: string; weight: string },
};

// The world the shots are drawn in. Same as the frame for vertical work.
export const W = STUDIO.width;
export const H = STUDIO.height;
