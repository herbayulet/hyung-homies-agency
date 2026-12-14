import React from 'react';
import { clamp, easeInOut, easeOut, kf, lerp } from '../../engine/anim';
import { Actor, Look, Pose, Pose as P, basePose, poseAt, walkPose, LEG_LEN } from '../../engine/rig';
import { ShotProps } from '../../engine/episode';
import { FONT } from '../../engine/fonts';
import { W } from '../../studio.config';
import { Set, Rain, cam, GROUND, CLOCK } from './set';

// The Last Honest Queue. Eight shots. Every beat is a pure function of the shot clock,
// so the storyboard and the film draw the same frames.

const BUDI: Look = {
  skin: '#C98E68',
  skinShade: '#B07A58',
  hand: '#C98E68',
  jacket: '#7A2E3C',
  jacketShade: '#5E2130',
  accent: '#E9C46A',
  limb: '#4A3038',
  line: '#12101A',
  shoe: '#20242E',
  face: '#1D2033',
  hair: '#1E1418',
  extra: 'hood',
};

const SARI: Look = {
  skin: '#F6EFE3',
  skinShade: '#E2D3BE',
  hand: '#F6EFE3',
  jacket: '#E0B62C',
  jacketShade: '#C09A1E',
  accent: '#2A9D8F',
  limb: '#E0B62C',
  line: '#14121C',
  shoe: '#2A2D3A',
  face: '#1D2033',
  hair: '#26202A',
  extra: 'bob',
};

const CLERK: Look = {
  skin: '#E8D9C4',
  skinShade: '#D3C2A9',
  hand: '#E8D9C4',
  jacket: '#7C93B4',
  jacketShade: '#647A9B',
  accent: '#24324A',
  limb: '#7C93B4',
  line: '#101018',
  shoe: '#14151A',
  face: '#1D2033',
  hair: '#1B1A20',
  extra: 'suit',
};

const SHADOW: Look = {
  skin: '#05070D',
  skinShade: '#05070D',
  hand: '#05070D',
  jacket: '#05070D',
  jacketShade: '#05070D',
  accent: '#05070D',
  limb: '#05070D',
  line: '#05070D',
  shoe: '#05070D',
  face: '#0A0E18',
  hair: '#05070D',
};

const S = 1.45;

const standAt = (x: number, extra: Partial<P> = {}, scale = S): P => ({
  ...basePose,
  x,
  y: GROUND - LEG_LEN * scale,
  scale,
  ...extra,
});

/** Mouth movement over a spoken line. */
const talkAt = (f: number, a: number, b: number) => (f >= a && f < b ? 0.15 + 0.85 * Math.abs(Math.sin(f * 1.35)) : 0);

/** A blink every period frames, two frames down and two up. */
const blinkAt = (f: number, offset = 0, period = 84) => {
  const p = (f + offset) % period;
  if (p < 2) return p / 2;
  if (p < 4) return 1 - (p - 2) / 2;
  return 0;
};

const Caption: React.FC<{ f: number; start: number; end: number; who: string; children: string }> = ({ f, start, end, who, children }) => {
  const o = clamp((f - start) / 5) * clamp((end - f) / 6);
  if (o <= 0.01) return null;
  return (
    <g transform={`translate(${W / 2} 1648)`} opacity={o}>
      <text textAnchor="middle" fontFamily={FONT.ui} fontSize={24} fill="#E9C46A" letterSpacing={5}>
        {who.toUpperCase()}
      </text>
      <text
        y={62}
        textAnchor="middle"
        fontFamily={FONT.title}
        fontWeight={800}
        fontSize={46}
        fill="#FFFFFF"
        stroke="#0A0C14"
        strokeWidth={10}
        paintOrder="stroke"
        letterSpacing={-0.5}
      >
        {children}
      </text>
    </g>
  );
};

/** The hook: on screen from the first beat, out before the second line lands. */
const Hook: React.FC<{ f: number }> = ({ f }) => {
  if (f > 74) return null;
  const inP = clamp(f / 7);
  const out = clamp((f - 60) / 14);
  const scale = 0.86 + 0.14 * (1 - Math.pow(1 - inP, 3));
  const y = 440 - 90 * out;
  const o = 1 - out;
  return (
    <g transform={`translate(${W / 2} ${y}) scale(${scale})`} opacity={o}>
      <text textAnchor="middle" fontFamily={FONT.title} fontWeight={800} fontSize={92} fill="#FFFFFF" stroke="#0A0C14" strokeWidth={16} paintOrder="stroke" letterSpacing={-2}>
        EVERYONE IN THIS
      </text>
      <text
        y={108}
        textAnchor="middle"
        fontFamily={FONT.title}
        fontWeight={800}
        fontSize={92}
        fill="#FFC978"
        stroke="#0A0C14"
        strokeWidth={16}
        paintOrder="stroke"
        letterSpacing={-2}
      >
        QUEUE IS LYING.
      </text>
    </g>
  );
};

const Idle: React.FC<{ f: number; t: number }> = () => null;

/* S1: the corner, both waiting, the hook lands on frame one. */
export const S1: React.FC<ShotProps> = ({ t, f }) => {
  const k = kf(t, [
    [0, 0],
    [45, 1],
  ]);
  const budi = standAt(386, {
    facing: 1,
    yaw: 0.5,
    look: 0.5,
    expr: 'tired',
    armL: { a: 4, b: 18 },
    armR: { a: 7, b: 15 },
    headTilt: -2,
    y: GROUND - LEG_LEN * S + Math.sin(f * 0.22) * 1.6,
  });
  const sari = standAt(700, {
    facing: -1,
    yaw: -0.4,
    look: -0.4,
    expr: 'neutral',
    armL: { a: 64, b: -126 },
    armR: { a: 58, b: -120 },
    headTilt: 1,
    blink: blinkAt(f, 10),
  });
  return (
    <g>
      <g transform={cam(540 + 4 * k, 1040 + 10 * k, 1.02 + 0.035 * k)}>
        <Set f={f} />
        <Actor pose={sari} look={SARI} />
        <Actor pose={budi} look={BUDI} />
      </g>
      <Hook f={f} />
    </g>
  );
};

/* S2: Budi points at the board and says the line he has said a hundred times. */
export const S2: React.FC<ShotProps> = ({ t, f }) => {
  const budi = poseAt(
    t,
    [
      {
        f: 0,
        p: standAt(386, { facing: 1, yaw: 0.55, look: 0.6, expr: 'tired', armL: { a: 4, b: 18 }, armR: { a: 7, b: 15 } }),
      },
      { f: 8, p: { headTilt: -4, look: 0.8 }, ease: easeOut },
      { f: 14, p: { armR: { a: 155, b: -4 }, handR: 'point' }, ease: easeOut },
      { f: 92, p: { armR: { a: 155, b: -4 } } },
      { f: 108, p: { armR: { a: 7, b: 15 }, handR: 'open' }, ease: easeInOut },
      { f: 120, p: { expr: 'smug', look: 0.3 } },
    ],
    standAt(386),
  );
  budi.talk = talkAt(t, 6, 80);
  budi.blink = blinkAt(t, 30);
  const sari = poseAt(
    t,
    [
      {
        f: 0,
        p: standAt(700, { facing: -1, yaw: -0.45, look: -0.5, expr: 'neutral', armL: { a: 64, b: -126 }, armR: { a: 58, b: -120 } }),
      },
      { f: 40, p: { headTilt: 3, look: -0.6 } },
      { f: 96, p: { yaw: -0.25, headTilt: -2, expr: 'smug', look: 0.1 } },
    ],
    standAt(700),
  );
  sari.blink = blinkAt(t, 52);
  return (
    <g>
      <g transform={cam(540, kf(t, [[0, 1118], [130, 1128]]), kf(t, [[0, 1.5], [130, 1.58]]))}>
        <Set f={f} />
        <Actor pose={sari} look={SARI} />
        <Actor pose={budi} look={BUDI} />
      </g>
      <Caption f={t} start={3} end={88} who="Budi">
        This is the line for the 9:15.
      </Caption>
      <Hook f={f} />
    </g>
  );
};

/* S3: Sari says the quiet part. The head turn sells it. */
export const S3: React.FC<ShotProps> = ({ t }) => {
  const sari = poseAt(
    t,
    [
      {
        f: 0,
        p: standAt(700, { facing: -1, yaw: -0.55, look: -0.5, expr: 'neutral', armL: { a: 64, b: -126 }, armR: { a: 58, b: -120 }, headTilt: 2 }),
      },
      { f: 3, p: { look: -0.55 }, ease: easeOut },
      { f: 52, p: { yaw: -0.5, look: 0.05, expr: 'smug', headTilt: -3 }, ease: easeInOut },
      { f: 78, p: { headTilt: -1 } },
    ],
    standAt(700),
  );
  sari.talk = talkAt(t, 5, 52);
  sari.blink = blinkAt(t, 0, 70);
  return (
    <g>
      <g transform={cam(700, 1072, kf(t, [[0, 2.28], [80, 2.36]]))}>
        <Set f={0} lamp={1} />
        <Actor pose={sari} look={SARI} />
      </g>
      <Caption f={t} start={1} end={58} who="Sari">
        There is no 9:15.
      </Caption>
    </g>
  );
};

/* S4: the clock has no hands. Hold on it. */
export const S4: React.FC<ShotProps> = ({ t, f }) => {
  const flick = (t > 14 && t < 19) || (t > 44 && t < 47) ? 0.35 : 1;
  return (
    <g>
      <g transform={cam(CLOCK.x + kf(t, [[0, -14], [75, 10]]), CLOCK.y + 12, kf(t, [[0, 2.05], [75, 2.18]]))}>
        <Set f={f} lamp={flick} />
        <Rain f={f} count={34} opacity={0.5} seed={29} speed={44} thick />
      </g>
      <g transform={`translate(${W / 2} 1650)`} opacity={clamp((t - 10) / 10) * clamp((68 - t) / 8)}>
        <text textAnchor="middle" fontFamily={FONT.ui} fontSize={22} fill="#8FA6C8" letterSpacing={6}>
          LEONIDA TRANSIT
        </text>
        <text y={44} textAnchor="middle" fontFamily={FONT.ui} fontSize={18} fill="#5F708F" letterSpacing={3}>
          NIGHT SERVICE
        </text>
      </g>
    </g>
  );
};

/* S5: Budi walks past Sari. "I was here first." */
export const S5: React.FC<ShotProps> = ({ t, f }) => {
  const stop = 54;
  const walkX = (tt: number) => lerp(386, 600, easeInOut(clamp(tt / stop)));
  const frozen = walkPose(walkX(stop), stop * 0.52, GROUND, S, { facing: 1 }, 1);
  const end = standAt(600, {
    facing: 1,
    yaw: 0.8,
    look: 0.8,
    expr: 'neutral',
    armL: { a: 4, b: 16 },
    armR: { a: 7, b: 14 },
    talk: talkAt(t, 12, 60),
  });
  const budi: Pose =
    t < stop
      ? walkPose(walkX(t), t * 0.52, GROUND, S, { expr: 'neutral', look: 0.4, talk: talkAt(t, 12, 60), blink: blinkAt(t, 20) }, 1)
      : poseAt(t, [{ f: stop, p: frozen }, { f: 70, p: end, ease: easeInOut }], frozen);
  budi.blink = t >= stop ? blinkAt(t, 20) : budi.blink;
  const sari = poseAt(
    t,
    [
      { f: 0, p: standAt(700, { facing: -1, yaw: -0.5, look: -0.8, expr: 'neutral', armL: { a: 64, b: -126 }, armR: { a: 58, b: -120 } }) },
      { f: 40, p: { yaw: -0.55, look: -0.9, headTilt: -2 } },
      { f: 60, p: { yaw: -0.5, look: -0.6, expr: 'smug' } },
    ],
    standAt(700),
  );
  sari.blink = blinkAt(t, 60);
  return (
    <g>
      <g transform={cam(kf(t, [[0, 480], [stop, 580], [120, 600]]), 1150, kf(t, [[0, 1.48], [120, 1.55]]))}>
        <Set f={f} />
        <Actor pose={sari} look={SARI} />
        <Actor pose={budi} look={BUDI} />
      </g>
      <Caption f={t} start={8} end={62} who="Budi">
        I was here first.
      </Caption>
    </g>
  );
};

/* S6: the shadow arrives late. Sari notices first. */
export const S6: React.FC<ShotProps> = ({ t, f }) => {
  const budi = poseAt(
    t,
    [
      { f: 0, p: standAt(600, { facing: 1, yaw: 0.85, look: 0.8, expr: 'neutral', armL: { a: 4, b: 16 }, armR: { a: 7, b: 14 } }) },
      { f: 36, p: { yaw: -0.6, look: -0.9, headTilt: 8, expr: 'worried' }, ease: easeInOut },
      { f: 58, p: { headTilt: 12, expr: 'shock' } },
      { f: 104, p: { headTilt: 6, expr: 'worried' } },
    ],
    standAt(600),
  );
  budi.blink = blinkAt(t, 8);
  const shadow = poseAt(
    t,
    [
      { f: 0, p: standAt(600, { facing: 1, yaw: 0.85, look: 0.8, expr: 'neutral', armL: { a: 4, b: 16 }, armR: { a: 7, b: 14 } }) },
      { f: 52, p: { headTilt: -8, look: -1, yaw: -0.6 }, ease: easeInOut },
      { f: 76, p: { armL: { a: 128, b: 18 }, handL: 'open' }, ease: easeOut },
      { f: 88, p: { armL: { a: 102, b: 24 } }, ease: easeInOut },
      { f: 100, p: { armL: { a: 138, b: 14 } }, ease: easeInOut },
      { f: 112, p: { armL: { a: 108, b: 22 } }, ease: easeInOut },
    ],
    standAt(600),
  );
  const sari = poseAt(
    t,
    [
      { f: 0, p: standAt(700, { facing: -1, yaw: -0.5, look: -0.8, expr: 'neutral', armL: { a: 64, b: -126 }, armR: { a: 58, b: -120 } }) },
      { f: 8, p: { headTilt: 8, look: -0.9 }, ease: easeOut },
      { f: 20, p: { armL: { a: 48, b: -4 }, handL: 'point' }, ease: easeOut },
      { f: 96, p: { armL: { a: 30, b: -10 } } },
    ],
    standAt(700),
  );
  sari.talk = talkAt(t, 6, 64);
  sari.blink = blinkAt(t, 34);
  return (
    <g>
      <g transform={cam(570, kf(t, [[0, 1242], [120, 1250]]), kf(t, [[0, 1.32], [120, 1.37]]))}>
        <Set f={f} />
        <g
          opacity={0.5}
          filter="url(#shadowSoft)"
          transform={`translate(600 ${GROUND}) rotate(-78) scale(0.8) translate(-600 ${-GROUND})`}
        >
          <Actor pose={shadow} look={SHADOW} shadow={0} rimId="flat" />
        </g>
        <Actor pose={budi} look={BUDI} />
        <Actor pose={sari} look={SARI} />
      </g>
      <Caption f={t} start={3} end={68} who="Sari">
        Then why is your shadow last?
      </Caption>
    </g>
  );
};

/* S7: the clerk is already there, under the clock. */
export const S7: React.FC<ShotProps> = ({ t, f }) => {
  const appear = clamp((t - 2) / 12);
  const flick = t < 16 ? (t % 6 < 3 ? 0.35 : 0.9) : 1;
  const budi = poseAt(
    t,
    [
      {
        f: 0,
        p: standAt(600, { facing: 1, yaw: 0.9, look: 0.8, expr: 'neutral', armL: { a: 4, b: 16 }, armR: { a: 7, b: 14 } }),
      },
      { f: 74, p: { yaw: 0.85, look: 0.9, headTilt: -2, expr: 'tired' } },
      { f: 78, p: { expr: 'smug' } },
      { f: 150, p: { yaw: 0.4, look: 0.4, headTilt: 2, expr: 'tired' } },
    ],
    standAt(600),
  );
  budi.talk = talkAt(t, 80, 136);
  budi.blink = blinkAt(t, 12);
  const sari = poseAt(
    t,
    [
      { f: 0, p: standAt(700, { facing: 1, yaw: 0.45, look: 0.6, expr: 'neutral', armL: { a: 64, b: -126 }, armR: { a: 58, b: -120 } }) },
      { f: 150, p: { yaw: 0.05, look: 0, headTilt: 2, expr: 'neutral' }, ease: easeInOut },
    ],
    standAt(700),
  );
  sari.blink = blinkAt(t, 48);
  const clerk = poseAt(
    t,
    [
      {
        f: 0,
        p: standAt(880, { facing: -1, yaw: -1, look: -0.8, expr: 'neutral', glasses: 0, armL: { a: 6, b: 10 }, armR: { a: 8, b: 8 } }),
      },
      { f: 12, p: { glasses: 1, headTilt: 2 }, ease: easeOut },
      { f: 14, p: { talk: talkAt(t, 14, 42) } },
      { f: 150, p: { headTilt: 16, look: -0.2, yaw: -0.8, glasses: 1 } },
      { f: 178, p: { yaw: 0, headTilt: 0, look: 0 } },
    ],
    standAt(880),
  );
  clerk.talk = talkAt(t, 14, 42);
  clerk.blink = blinkAt(t, 66, 92);
  return (
    <g>
      <g transform={cam(680, 1150, kf(t, [[0, 1.38], [195, 1.45]]))}>
        <Set f={f} lamp={flick} />
        <Actor pose={sari} look={SARI} />
        <Actor pose={budi} look={BUDI} />
        <g opacity={appear}>
          <Actor pose={clerk} look={CLERK} />
        </g>
      </g>
      <Caption f={t} start={10} end={46} who="Clerk">
        Name?
      </Caption>
      <Caption f={t} start={76} end={140} who="Budi">
        I think you know.
      </Caption>
    </g>
  );
};

/* S8: the moral, and the next episode. */
export const S8: React.FC<ShotProps> = ({ t, f }) => {
  const o = (start: number) => clamp((t - start) / 10);
  return (
    <g>
      <rect x={-200} width={W + 400} height={1920} fill="#05060D" />
      <Rain f={f} count={44} opacity={0.14} seed={41} speed={34} />
      <g transform={`translate(${W / 2} 700)`}>
        <text y={0} textAnchor="middle" fontFamily={FONT.title} fontWeight={800} fontSize={104} fill="#FFFFFF" opacity={o(4)} letterSpacing={-2}>
          SMALL LIES
        </text>
        <text y={128} textAnchor="middle" fontFamily={FONT.title} fontWeight={800} fontSize={104} fill="#FFC978" opacity={o(12)} letterSpacing={-2}>
          MAKE LONG
        </text>
        <text y={256} textAnchor="middle" fontFamily={FONT.title} fontWeight={800} fontSize={104} fill="#FFC978" opacity={o(20)} letterSpacing={-2}>
          QUEUES.
        </text>
        <rect x={-170} y={306} width={340} height={6} rx={3} fill="#E9C46A" opacity={o(24) * 0.8} />
        <text y={384} textAnchor="middle" fontFamily={FONT.ui} fontSize={30} fill="#F1E7D4" letterSpacing={12} opacity={o(30)}>
          HYUNG HOMIES
        </text>
        <text y={470} textAnchor="middle" fontFamily={FONT.ui} fontSize={20} fill="#8FA6C8" letterSpacing={4} opacity={o(38)}>
          EPISODE 2: THE MAN WHO SOLD HIS SPOT
        </text>
        <text y={508} textAnchor="middle" fontFamily={FONT.ui} fontSize={16} fill="#5F708F" letterSpacing={3} opacity={o(46)}>
          NEW EPISODE TOMORROW
        </text>
      </g>
    </g>
  );
};
