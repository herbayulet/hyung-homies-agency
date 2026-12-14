import React from 'react';
import { clamp, easeInOut, easeOut, kf, lerp } from '../../engine/anim';
import { Actor, Look, Pose, basePose, poseAt, walkPose, LEG_LEN } from '../../engine/rig';
import { ShotProps } from '../../engine/episode';
import { FONT } from '../../engine/fonts';
import { W } from '../../studio.config';
import { Set, Bus, BusInterior, Rain, cam, GROUND } from './set';

// Duitnya Jatuh. Eight beats, one night, one small lie.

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

const S = 1.45;
const BUDI_X = 520;
const SARI_X = 740;

const standAt = (x: number, extra: Partial<Pose> = {}, scale = S): Pose => ({
  ...basePose,
  x,
  y: GROUND - LEG_LEN * scale,
  scale,
  ...extra,
});

const talkAt = (f: number, a: number, b: number) => (f >= a && f < b ? 0.15 + 0.85 * Math.abs(Math.sin(f * 1.35)) : 0);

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

const Hook: React.FC<{ f: number }> = ({ f }) => {
  if (f > 104) return null;
  const inP = clamp(f / 7);
  const out = clamp((f - 88) / 16);
  const scale = 0.9 + 0.1 * (1 - Math.pow(1 - inP, 3));
  const o = 1 - out;
  return (
    <g transform={`translate(${W / 2} ${318 - 50 * out}) scale(${scale})`} opacity={o}>
      <text textAnchor="middle" fontFamily={FONT.title} fontWeight={800} fontSize={80} fill="#FFFFFF" stroke="#0A0C14" strokeWidth={14} paintOrder="stroke" letterSpacing={-2}>
        JANGAN PERCAYA
      </text>
      <text y={96} textAnchor="middle" fontFamily={FONT.title} fontWeight={800} fontSize={80} fill="#FFC978" stroke="#0A0C14" strokeWidth={14} paintOrder="stroke" letterSpacing={-2}>
        ORANG DI HALTE.
      </text>
    </g>
  );
};

const EndCard: React.FC<{ f: number }> = ({ f }) => {
  const o = (start: number) => clamp((f - start) / 10);
  return (
    <g>
      <rect width={W} height={1920} fill="#05060D" />
      <g transform={`translate(${W / 2} 640)`}>
        <text textAnchor="middle" fontFamily={FONT.title} fontWeight={800} fontSize={104} fill="#FFFFFF" opacity={o(3)} letterSpacing={-2}>JANGAN NIPU</text>
        <text y={128} textAnchor="middle" fontFamily={FONT.title} fontWeight={800} fontSize={104} fill="#FFC978" opacity={o(10)} letterSpacing={-2}>ORANG YANG</text>
        <text y={256} textAnchor="middle" fontFamily={FONT.title} fontWeight={800} fontSize={104} fill="#FFC978" opacity={o(17)} letterSpacing={-2}>PEGANG SETIR.</text>
        <rect x={-170} y={306} width={340} height={6} rx={3} fill="#E9C46A" opacity={o(24) * 0.8} />
        <text y={384} textAnchor="middle" fontFamily={FONT.ui} fontSize={30} fill="#F1E7D4" letterSpacing={12} opacity={o(30)}>HYUNG HOMIES</text>
        <text y={470} textAnchor="middle" fontFamily={FONT.ui} fontSize={20} fill="#8FA6C8" letterSpacing={4} opacity={o(38)}>EPISODE 2: TAMU TAK DIUNDANG</text>
        <text y={510} textAnchor="middle" fontFamily={FONT.ui} fontSize={16} fill="#5F708F" letterSpacing={3} opacity={o(46)}>BESOK</text>
      </g>
    </g>
  );
};

/* S1: two people, one bus stop, no reason to trust anyone. */
export const S1: React.FC<ShotProps> = ({ t, f }) => {
  const k = kf(t, [
    [0, 0],
    [150, 1],
  ]);
  const budi = standAt(BUDI_X, {
    facing: 1,
    yaw: 0.2,
    look: 0.2,
    expr: 'tired',
    armL: { a: 4, b: 16 },
    armR: { a: 7, b: 14 },
    headTilt: -2,
    y: GROUND - LEG_LEN * S + Math.sin(f * 0.22) * 1.6,
  });
  const sari = standAt(SARI_X, {
    facing: -1,
    yaw: -0.3,
    look: -0.2,
    expr: 'neutral',
    armL: { a: 64, b: -126 },
    armR: { a: 58, b: -120 },
    headTilt: 1,
    blink: blinkAt(f, 10),
  });
  return (
    <g>
      <g transform={cam(540, 1050 + 8 * k, 1.02 + 0.04 * k)}>
        <Set f={f} />
        <Actor pose={sari} look={SARI} />
        <Actor pose={budi} look={BUDI} />
      </g>
      <Hook f={f} />
    </g>
  );
};

/* S2: the bus arrives. Both look left. */
export const S2: React.FC<ShotProps> = ({ t, f }) => {
  const busX = kf(t, [
    [0, -980],
    [54, 0],
    [90, 0],
  ], easeOut);
  const budi = standAt(BUDI_X, {
    facing: 1,
    yaw: -0.55,
    look: -0.9,
    expr: 'neutral',
    armL: { a: 4, b: 16 },
    armR: { a: 7, b: 14 },
    headTilt: 2,
    blink: blinkAt(t, 22),
  });
  const sari = standAt(SARI_X, {
    facing: -1,
    yaw: -0.4,
    look: -0.9,
    expr: 'neutral',
    armL: { a: 30, b: -20 },
    armR: { a: 24, b: -12 },
    headTilt: 3,
    blink: blinkAt(t, 48),
  });
  return (
    <g>
      <g transform={cam(560, 1040, 1.02)}>
        <Set f={f} />
        <Bus f={f} x={busX} door={1} />
        <Actor pose={budi} look={BUDI} />
        <Actor pose={sari} look={SARI} />
      </g>
    </g>
  );
};

/* S3: "Mas, duitnya jatuh." */
export const S3: React.FC<ShotProps> = ({ t, f }) => {
  const budi = poseAt(
    t,
    [
      { f: 0, p: standAt(BUDI_X, { facing: 1, yaw: -0.1, look: -0.2, expr: 'neutral', armL: { a: 4, b: 16 }, armR: { a: 7, b: 14 } }) },
      { f: 28, p: { tilt: 6, headTilt: 20, look: -0.8, expr: 'worried' }, ease: easeInOut },
      { f: 96, p: { headTilt: 16, tilt: 4 } },
    ],
    standAt(BUDI_X),
  );
  budi.blink = blinkAt(t, 30);
  const sari = poseAt(
    t,
    [
      { f: 0, p: standAt(SARI_X, { facing: -1, yaw: -0.3, look: -0.4, expr: 'neutral', armL: { a: 64, b: -126 }, armR: { a: 58, b: -120 } }) },
      { f: 10, p: { armL: { a: 48, b: -4 }, handL: 'point', headTilt: 8, look: -0.9, expr: 'smug' }, ease: easeOut },
      { f: 92, p: { armL: { a: 40, b: -8 } } },
    ],
    standAt(SARI_X),
  );
  sari.talk = talkAt(t, 18, 90);
  sari.blink = blinkAt(t, 60);
  return (
    <g>
      <g transform={cam(610, 1100, kf(t, [[0, 1.1], [120, 1.16]]))}>
        <Set f={f} />
        <Bus f={f} x={0} door={1} />
        <Actor pose={budi} look={BUDI} />
        <Actor pose={sari} look={SARI} />
      </g>
      <Caption f={t} start={10} end={100} who="Sari">
        Mas, duitnya jatuh.
      </Caption>
    </g>
  );
};

/* S4: she walks to the door, he is still on the ground. */
export const S4: React.FC<ShotProps> = ({ t, f }) => {
  const stop = 72;
  const wx = (tt: number) => lerp(SARI_X, 238, easeInOut(clamp(tt / stop)));
  const frozen = walkPose(wx(stop), stop * 0.55, GROUND, S, { facing: -1 }, -1);
  const atDoor = standAt(238, {
    facing: 1,
    yaw: 0.7,
    look: 0.9,
    expr: 'smug',
    armL: { a: 8, b: 14 },
    armR: { a: 6, b: 10 },
    headTilt: -2,
  });
  const sari: Pose =
    t < stop
      ? walkPose(wx(t), t * 0.55, GROUND, S, { expr: 'smug', look: 0.5, yaw: -0.45, talk: 0, blink: blinkAt(t, 20) }, -1)
      : poseAt(t, [{ f: stop, p: frozen }, { f: 84, p: atDoor, ease: easeInOut }], frozen);
  const fade = t > 88 ? clamp((100 - t) / 12) : 1;
  const budi = poseAt(
    t,
    [
      { f: 0, p: standAt(BUDI_X, { facing: 1, yaw: -0.1, look: -0.6, expr: 'worried', tilt: 6, headTilt: 18, armL: { a: 4, b: 16 }, armR: { a: 7, b: 14 } }) },
      { f: 58, p: { tilt: 2, headTilt: 4, look: 0, expr: 'neutral' }, ease: easeInOut },
      { f: 96, p: { look: 0.4, headTilt: 2 } },
    ],
    standAt(BUDI_X),
  );
  budi.talk = talkAt(t, 27, 75);
  budi.blink = blinkAt(t, 44);
  return (
    <g>
      <g transform={cam(kf(t, [[0, 640], [stop, 510], [120, 500]]), 1120, kf(t, [[0, 1.16], [120, 1.22]]))}>
        <Set f={f} />
        <Bus f={f} x={0} door={t > 88 ? clamp((100 - t) / 12) : 1} />
        <Actor pose={budi} look={BUDI} />
        <g opacity={fade}>
          <Actor pose={sari} look={SARI} />
        </g>
      </g>
      <Caption f={t} start={22} end={66} who="Budi">
        Hah?
      </Caption>
    </g>
  );
};

/* S5: the bus leaves. So does the coin. */
export const S5: React.FC<ShotProps> = ({ t, f }) => {
  const busX = kf(t, [
    [8, 0],
    [70, 1250],
  ], easeInOut);
  const budi = poseAt(
    t,
    [
      { f: 0, p: standAt(BUDI_X, { facing: 1, yaw: 0.8, look: 0.9, expr: 'worried', armL: { a: 4, b: 16 }, armR: { a: 7, b: 14 } }) },
      { f: 42, p: { yaw: 0.2, look: -0.2, headTilt: 8 }, ease: easeInOut },
      { f: 58, p: { yaw: -0.1, look: -0.8, headTilt: 20, expr: 'tired' } },
    ],
    standAt(BUDI_X),
  );
  budi.blink = blinkAt(t, 14);
  const coinY = kf(t, [[8, 1268], [20, 1500], [26, 1468], [32, 1500]]);
  return (
    <g>
      <g transform={cam(540, 1180, kf(t, [[0, 1.12], [90, 1.16]]))}>
        <Set f={f} />
        <Bus f={f} x={busX} door={0} />
        <Actor pose={budi} look={BUDI} />
        {t > 6 ? (
          <g>
            <circle cx={500} cy={coinY} r={26} fill="#FFD9A0" opacity={0.25} />
            <circle cx={500} cy={coinY} r={12} fill="#E9C46A" stroke="#8A6A1E" strokeWidth={3} />
          </g>
        ) : null}
      </g>
    </g>
  );
};

/* S6: inside the bus. She thinks she won. */
export const S6: React.FC<ShotProps> = ({ t, f }) => {
  const sari = standAt(
    540,
    {
      facing: 1,
      yaw: 0.45,
      look: 0.2,
      expr: 'smug',
      armL: { a: 150, b: 10 },
      handL: 'open',
      armR: { a: 8, b: 20 },
      headTilt: -2,
      blink: blinkAt(t, 24),
    },
    1.75,
  );
  sari.talk = talkAt(t, 8, 58);
  return (
    <g>
      <g transform={cam(540, 930, kf(t, [[0, 1.12], [90, 1.17]]))}>
        <BusInterior f={f} driver={0} />
        <Actor pose={sari} look={SARI} />
      </g>
      <Caption f={t} start={8} end={58} who="Sari">
        Gampang.
      </Caption>
    </g>
  );
};

/* S7: the mirror answers. */
export const S7: React.FC<ShotProps> = ({ t, f }) => {
  const sari = poseAt(
    t,
    [
      {
        f: 0,
        p: standAt(
          540,
          {
            facing: 1,
            yaw: 0.45,
            look: 0.2,
            expr: 'smug',
            armL: { a: 150, b: 10 },
            handL: 'open',
            armR: { a: 8, b: 20 },
            headTilt: -2,
          },
          1.75,
        ),
      },
      { f: 18, p: { yaw: 0.1, look: 0.9, headTilt: -12 }, ease: easeInOut },
      { f: 46, p: { expr: 'shock', headTilt: -14, y: GROUND - LEG_LEN * 1.75 - 4 }, ease: easeOut },
      { f: 96, p: { headTilt: -8, y: GROUND - LEG_LEN * 1.75 } },
    ],
    standAt(540, {}, 1.75),
  );
  sari.talk = talkAt(t, 6, 80) || talkAt(t, 96, 140);
  sari.blink = blinkAt(t, 8);
  const driver = clamp((t - 4) / 10);
  return (
    <g>
      <g transform={cam(560, 900, kf(t, [[0, 1.14], [150, 1.2]]))}>
        <BusInterior f={f} driver={driver} />
        <Actor pose={sari} look={SARI} />
      </g>
      <Caption f={t} start={4} end={78} who="Budi">
        Duitnya nggak jatuh.
      </Caption>
      <Caption f={t} start={88} end={138} who="Budi">
        Karcis?
      </Caption>
    </g>
  );
};

/* S8: the moral. */
export const S8: React.FC<ShotProps> = ({ t }) => <EndCard f={t} />;
