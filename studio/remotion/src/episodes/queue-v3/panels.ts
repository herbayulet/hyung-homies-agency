// Duitnya Jatuh. Motion comic: seven Canva-style panels, camera moves, Indonesian voice.

export type Cam = { x: number; y: number; s: number };
export type Caption = { start: number; end: number; who: string; text: string };
export type Panel = {
  id: string;
  src: string;
  ratio: number; // image width / height
  from: number;
  dur: number;
  cam: [Cam, Cam];
  exterior?: boolean;
  seed?: number;
  captions?: Caption[];
  endcard?: boolean;
};

export const PANELS: Panel[] = [
  {
    id: 'P1',
    src: 'panels/p1-waiting.png',
    ratio: 1.0219,
    from: 0,
    dur: 150,
    cam: [
      { x: 540, y: 960, s: 1.01 },
      { x: 540, y: 948, s: 1.06 },
    ],
    exterior: true,
    seed: 3,
  },
  {
    id: 'P2',
    src: 'panels/p2-bus-arrives.png',
    ratio: 1.2595,
    from: 150,
    dur: 90,
    cam: [
      { x: 540, y: 960, s: 1.02 },
      { x: 512, y: 950, s: 1.07 },
    ],
    exterior: true,
    seed: 7,
  },
  {
    id: 'P3',
    src: 'panels/p3-trick.png',
    ratio: 1.2595,
    from: 240,
    dur: 120,
    cam: [
      { x: 540, y: 960, s: 1.02 },
      { x: 540, y: 950, s: 1.08 },
    ],
    exterior: true,
    seed: 11,
    captions: [{ start: 10, end: 100, who: 'Sari', text: 'Mas, duitnya jatuh.' }],
  },
  {
    id: 'P4',
    src: 'panels/p4-boarding.png',
    ratio: 1.1592,
    from: 360,
    dur: 120,
    cam: [
      { x: 540, y: 960, s: 1.02 },
      { x: 520, y: 950, s: 1.08 },
    ],
    exterior: true,
    seed: 15,
    captions: [{ start: 18, end: 66, who: 'Budi', text: 'Hah?' }],
  },
  {
    id: 'P5',
    src: 'panels/p5-alone.png',
    ratio: 1.1592,
    from: 480,
    dur: 90,
    cam: [
      { x: 540, y: 960, s: 1.02 },
      { x: 540, y: 960, s: 1.06 },
    ],
    exterior: true,
    seed: 19,
  },
  {
    id: 'P6',
    src: 'panels/p6-inside.png',
    ratio: 1.1017,
    from: 570,
    dur: 90,
    cam: [
      { x: 540, y: 960, s: 1.02 },
      { x: 540, y: 945, s: 1.07 },
    ],
    seed: 23,
    captions: [{ start: 8, end: 58, who: 'Sari', text: 'Gampang.' }],
  },
  {
    id: 'P7',
    src: 'panels/p7-reveal.png',
    ratio: 1.1017,
    from: 660,
    dur: 150,
    cam: [
      { x: 540, y: 960, s: 1.02 },
      { x: 545, y: 940, s: 1.08 },
    ],
    seed: 27,
    captions: [
      { start: 4, end: 78, who: 'Budi', text: 'Duitnya nggak jatuh.' },
      { start: 88, end: 138, who: 'Budi', text: 'Karcis?' },
    ],
  },
  {
    id: 'P8',
    src: 'panels/p1-waiting.png',
    ratio: 1.0219,
    from: 810,
    dur: 90,
    cam: [
      { x: 540, y: 960, s: 1 },
      { x: 540, y: 960, s: 1 },
    ],
    endcard: true,
  },
];

export const TOTAL = PANELS.reduce((n, p) => n + p.dur, 0);
