import React from 'react';
import { rnd } from '../../engine/anim';
import { FONT } from '../../engine/fonts';
import { Actor, Look, basePose } from '../../engine/rig';
import { W, H } from '../../studio.config';

// The world: a night bus stop in Leonida. One location, drawn once, reused by every shot.
// Ground line, shelter, the 9:15 board, and a station clock with no hands.

export const GROUND = 1500;
export const CLOCK = { x: 880, y: 905, r: 96 };

export const cam = (cx: number, cy: number, s: number) =>
  `translate(${W / 2} ${H / 2}) scale(${s}) translate(${-cx} ${-cy})`;

/** Rain: deterministic streaks from the frame number, so any frame renders the same. */
export const Rain: React.FC<{ f: number; count?: number; opacity?: number; speed?: number; seed?: number; thick?: boolean }> = ({
  f,
  count = 64,
  opacity = 0.4,
  speed = 27,
  seed = 3,
  thick = false,
}) => (
  <g opacity={opacity} stroke="#A9BEEA" strokeLinecap="round">
    {Array.from({ length: count }).map((_, i) => {
      const x = rnd(seed, i) * 1180 - 50;
      const len = (thick ? 46 : 24) + rnd(seed + 1, i) * (thick ? 60 : 46);
      const y = ((rnd(seed + 2, i) * 2100 + f * speed * (0.7 + rnd(seed + 3, i) * 0.7)) % 2100) - 90;
      return (
        <line
          key={i}
          x1={x}
          y1={y}
          x2={x - 11}
          y2={y + len}
          strokeWidth={(thick ? 2.4 : 1.2) + rnd(seed + 4, i) * (thick ? 2.2 : 1.5)}
          opacity={0.3 + rnd(seed + 5, i) * 0.7}
        />
      );
    })}
  </g>
);

const FAR = Array.from({ length: 14 }, (_, i) => ({ x: i * 84 - 34, w: 76, h: 110 + rnd(7, i) * 190, base: 1180 }));
const NEAR = Array.from({ length: 9 }, (_, i) => ({ x: i * 134 - 50, w: 124, h: 150 + rnd(11, i) * 230, base: 1264 }));

const Skyline: React.FC = () => (
  <g>
    {FAR.map((b, i) => (
      <g key={`f${i}`}>
        <rect x={b.x} y={b.base - b.h} width={b.w} height={b.h} fill="#0B0F24" />
        {[0, 1, 2].map((c) =>
          [0, 1, 2, 3, 4].map((r) => {
            const on = rnd(21 + i, c * 7 + r) > 0.62;
            return on ? (
              <rect key={`${c}-${r}`} x={b.x + 12 + c * 22} y={b.base - b.h + 18 + r * 26} width={7} height={10} fill={rnd(i + 5, c + r) > 0.5 ? '#FFC978' : '#8FB4E8'} opacity={0.5 + rnd(i, c + r) * 0.4} />
            ) : null;
          }),
        )}
      </g>
    ))}
    {NEAR.map((b, i) => (
      <g key={`n${i}`}>
        <rect x={b.x} y={b.base - b.h} width={b.w} height={b.h} fill="#070A18" />
        {[0, 1, 2].map((c) =>
          [0, 1, 2, 3, 4, 5].map((r) =>
            rnd(31 + i, c * 9 + r) > 0.72 ? (
              <rect key={`${c}-${r}`} x={b.x + 16 + c * 34} y={b.base - b.h + 20 + r * 30} width={10} height={12} fill="#FFD08A" opacity={0.35 + rnd(i + 2, c + r) * 0.45} />
            ) : null,
          ),
        )}
      </g>
    ))}
    {/* a crane on the right, because every city at night has one */}
    <g stroke="#0A0D1C" strokeWidth={6} fill="none" opacity={0.9}>
      <path d="M 1010 1264 L 1010 900 M 940 940 L 1060 940 M 1010 900 L 960 940 M 1010 900 L 1060 940 M 1060 940 L 1060 1000" />
    </g>
  </g>
);

const Clock: React.FC<{ f: number; lamp: number }> = ({ f, lamp }) => {
  const ticks = Array.from({ length: 12 });
  const drip = ((f * 5) % 90) / 90; // a drop running down the glass
  return (
    <g>
      {/* pole and bracket */}
      <rect x={CLOCK.x - 8} y={CLOCK.y} width={16} height={GROUND - CLOCK.y} fill="#0C101C" />
      <rect x={CLOCK.x - 8} y={CLOCK.y} width={16} height={GROUND - CLOCK.y} fill="#1B2338" opacity={0.35} />
      <rect x={CLOCK.x - 26} y={CLOCK.y - 6} width={52} height={12} rx={4} fill="#0C101C" />
      {/* face */}
      <circle cx={CLOCK.x} cy={CLOCK.y} r={CLOCK.r + 12} fill="#0A0E1A" />
      <circle cx={CLOCK.x} cy={CLOCK.y} r={CLOCK.r} fill="#E9E3D2" stroke="#0A0E1A" strokeWidth={5} />
      <circle cx={CLOCK.x} cy={CLOCK.y} r={CLOCK.r - 10} fill="none" stroke="#CFC6B0" strokeWidth={2} />
      {ticks.map((_, i) => {
        const a = (i * 30 * Math.PI) / 180;
        const big = i % 3 === 0;
        return (
          <line
            key={i}
            x1={CLOCK.x + Math.sin(a) * (CLOCK.r - (big ? 22 : 14))}
            y1={CLOCK.y - Math.cos(a) * (CLOCK.r - (big ? 22 : 14))}
            x2={CLOCK.x + Math.sin(a) * (CLOCK.r - 8)}
            y2={CLOCK.y - Math.cos(a) * (CLOCK.r - 8)}
            stroke="#20263A"
            strokeWidth={big ? 5 : 3}
            strokeLinecap="round"
          />
        );
      })}
      {['12', '3', '6', '9'].map((n, i) => {
        const a = (i * 90 * Math.PI) / 180;
        return (
          <text
            key={n}
            x={CLOCK.x + Math.sin(a) * (CLOCK.r - 34)}
            y={CLOCK.y - Math.cos(a) * (CLOCK.r - 34) + 8}
            textAnchor="middle"
            fontFamily={FONT.ui}
            fontSize={20}
            fill="#20263A"
            opacity={0.85}
          >
            {n}
          </text>
        );
      })}
      {/* no hands. the hub is there, the hands are not. */}
      <circle cx={CLOCK.x} cy={CLOCK.y} r={7} fill="#20263A" />
      <circle cx={CLOCK.x} cy={CLOCK.y} r={3} fill="#E9E3D2" />
      <path d={`M ${CLOCK.x + 22} ${CLOCK.y - 58} q 10 18 -2 30 q -8 10 2 22`} stroke="#B9AE96" strokeWidth={2} fill="none" opacity={0.7} />
      {/* a drip on the glass */}
      <circle cx={CLOCK.x - 30} cy={CLOCK.y - CLOCK.r + 14 + drip * CLOCK.r * 1.4} r={3.5} fill="#BBD3F2" opacity={0.7} />
      {/* small brand plate, lit like everything else on this corner */}
      <rect x={CLOCK.x - 46} y={CLOCK.y + CLOCK.r - 2} width={92} height={22} rx={5} fill="#0C101C" />
      <text x={CLOCK.x} y={CLOCK.y + CLOCK.r + 15} textAnchor="middle" fontFamily={FONT.ui} fontSize={13} fill="#FFC978" opacity={0.8 * lamp} letterSpacing={2}>
        LEONIDA
      </text>
    </g>
  );
};

const Poster: React.FC = () => (
  <g>
    <rect x={150} y={1000} width={132} height={232} rx={6} fill="#12182B" stroke="#2A3550" strokeWidth={3} />
    <rect x={160} y={1010} width={112} height={150} rx={4} fill="url(#posterSun)" />
    <circle cx={216} cy={1090} r={34} fill="#FFB45E" opacity={0.9} />
    <path d="M 160 1114 Q 192 1082 216 1106 Q 248 1076 272 1112 L 272 1160 L 160 1160 Z" fill="#7A3E52" />
    <path d="M 160 1136 Q 198 1114 232 1132 Q 256 1122 272 1136 L 272 1160 L 160 1160 Z" fill="#4A2A3E" />
    <text x={216} y={1182} textAnchor="middle" fontFamily={FONT.ui} fontSize={15} fill="#F1E7D4" letterSpacing={2}>
      LEONIDA
    </text>
    <text x={216} y={1204} textAnchor="middle" fontFamily={FONT.ui} fontSize={10} fill="#9FB0CF" letterSpacing={1}>
      NIGHTS / 9 PM
    </text>
  </g>
);

export const Set: React.FC<{ f: number; lamp?: number }> = ({ f, lamp = 1 }) => {
  const glow = 0.55 + 0.45 * lamp;
  return (
    <g>
      <defs>
        <linearGradient id="skyV" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#04050E" />
          <stop offset="52%" stopColor="#0A1030" />
          <stop offset="82%" stopColor="#1B2248" />
          <stop offset="100%" stopColor="#2A2C55" />
        </linearGradient>
        <radialGradient id="moonGlow">
          <stop offset="0%" stopColor="#DDE6FF" stopOpacity={0.5} />
          <stop offset="35%" stopColor="#8FA6D8" stopOpacity={0.16} />
          <stop offset="100%" stopColor="#8FA6D8" stopOpacity={0} />
        </radialGradient>
        <linearGradient id="coneV" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#FFD9A0" stopOpacity={0.34 * glow} />
          <stop offset="100%" stopColor="#FFD9A0" stopOpacity={0} />
        </linearGradient>
        <linearGradient id="reflWarm" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#FFC978" stopOpacity={0.22 * glow} />
          <stop offset="100%" stopColor="#FFC978" stopOpacity={0} />
        </linearGradient>
        <linearGradient id="reflCool" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#9FC0FF" stopOpacity={0.16} />
          <stop offset="100%" stopColor="#9FC0FF" stopOpacity={0} />
        </linearGradient>
        <linearGradient id="posterSun" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#2A2447" />
          <stop offset="60%" stopColor="#7A3E52" />
          <stop offset="100%" stopColor="#E08A4E" />
        </linearGradient>
        <linearGradient id="glassV" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#16203A" stopOpacity={0.85} />
          <stop offset="100%" stopColor="#0B1122" stopOpacity={0.55} />
        </linearGradient>
        <filter id="shadowSoft" x="-30%" y="-30%" width="160%" height="160%">
          <feGaussianBlur stdDeviation={2.4} />
        </filter>
        <filter id="softBig" x="-40%" y="-40%" width="180%" height="180%">
          <feGaussianBlur stdDeviation={22} />
        </filter>
        <filter id="flat">
          <feOffset dx={0} dy={0} />
        </filter>
      </defs>

      {/* sky, moon, clouds. The sky and the road run past the frame so the camera can drift. */}
      <rect x={-400} y={0} width={W + 800} height={1264} fill="url(#skyV)" />
      <circle cx={842} cy={296} r={230} fill="url(#moonGlow)" />
      <circle cx={842} cy={296} r={64} fill="#E8EDFF" />
      <circle cx={818} cy={280} r={14} fill="#D5DCF3" opacity={0.7} />
      <circle cx={860} cy={330} r={9} fill="#D5DCF3" opacity={0.5} />
      <g opacity={0.55}>
        <ellipse cx={300} cy={430} rx={280} ry={42} fill="#0A0D1F" />
        <ellipse cx={760} cy={500} rx={330} ry={36} fill="#0A0D1F" />
        <ellipse cx={980} cy={350} rx={200} ry={28} fill="#0A0D1F" />
      </g>
      <Skyline />
      <Rain f={f} count={84} opacity={0.4} seed={3} />

      {/* pavement and road */}
      <rect x={-400} y={GROUND} width={W + 800} height={H - GROUND} fill="#080B14" />
      <rect x={0} y={GROUND} width={W} height={8} fill="#1A2136" />
      <rect x={0} y={GROUND + 210} width={W} height={4} fill="#141A2A" opacity={0.7} />
      {/* wet reflections */}
      <g filter="url(#softBig)">
        <rect x={210} y={GROUND} width={420} height={420} fill="url(#reflWarm)" />
        <rect x={790} y={GROUND} width={200} height={380} fill="url(#reflCool)" />
        <rect x={430} y={GROUND} width={300} height={330} fill="url(#reflWarm)" opacity={0.5} />
      </g>
      {/* puddles and ripples */}
      {[
        [300, 1728, 150, 26],
        [790, 1810, 190, 30],
        [560, 1860, 120, 20],
      ].map(([px, py, rx, ry], k) => (
        <g key={k}>
          <ellipse cx={px} cy={py} rx={rx} ry={ry} fill="#0D1424" />
          <ellipse cx={px} cy={py} rx={rx} ry={ry} fill="url(#reflCool)" opacity={0.25} />
          {[0, 1, 2].map((r) => {
            const p = ((f + r * 26 + k * 13) % 78) / 78;
            return <ellipse key={r} cx={px} cy={py} rx={18 + p * rx * 0.8} ry={4 + p * ry * 0.8} fill="none" stroke="#9FC0FF" strokeWidth={1.6} opacity={0.28 * (1 - p)} />;
          })}
        </g>
      ))}

      {/* shelter: back glass, roof, bench, lamp */}
      <rect x={110} y={920} width={590} height={560} fill="url(#glassV)" />
      {[110, 330, 550, 700].map((x) => (
        <rect key={x} x={x - 5} y={920} width={10} height={560} fill="#0A0E1A" />
      ))}
      <rect x={110} y={920} width={590} height={14} fill="#1E2A44" opacity={0.8} />
      <Poster />
      {/* the 9:15 board, on a pole above the roof where everyone can see it and nobody questions it */}
      <rect x={635} y={812} width={10} height={54} fill="#0B0F1A" />
      <g>
        <rect x={540} y={716} width={200} height={96} rx={8} fill="#0A0F1D" stroke="#2C3854" strokeWidth={4} />
        <rect x={550} y={726} width={180} height={76} rx={5} fill="#0D1424" />
        <text x={640} y={748} textAnchor="middle" fontFamily={FONT.ui} fontSize={14} fill="#8FA6C8" letterSpacing={3}>
          NEXT BUS
        </text>
        <text x={640} y={786} textAnchor="middle" fontFamily={FONT.title} fontWeight={800} fontSize={40} fill="#FFC978" letterSpacing={2}>
          9:15
        </text>
        <circle cx={712} cy={732} r={3.5} fill="#FF6B5A" opacity={f % 60 < 38 ? 0.9 : 0.25} />
      </g>
      {/* bench */}
      <g>
        <rect x={170} y={1300} width={300} height={22} rx={6} fill="#2A2233" />
        <rect x={170} y={1322} width={300} height={10} fill="#1A1522" />
        <rect x={192} y={1332} width={12} height={168} fill="#1A1522" />
        <rect x={436} y={1332} width={12} height={168} fill="#1A1522" />
      </g>
      {/* roof and poles */}
      <rect x={72} y={862} width={666} height={30} rx={6} fill="#0B0F1A" />
      <rect x={72} y={862} width={666} height={8} fill="#232C42" opacity={0.7} />
      <rect x={92} y={892} width={16} height={608} fill="#0B0F1A" />
      <rect x={704} y={892} width={16} height={608} fill="#0B0F1A" />
      {/* lamp strip under the roof */}
      <rect x={250} y={892} width={350} height={9} rx={4} fill="#FFD9A0" opacity={glow} />
      <ellipse cx={425} cy={900} rx={230} ry={46} fill="#FFD9A0" opacity={0.22 * glow} />
      <g filter="url(#softBig)">
        <polygon points="255,900 595,900 690,1500 160,1500" fill="url(#coneV)" />
      </g>

      <Clock f={f} lamp={lamp} />
      <Rain f={f} count={22} opacity={0.26} seed={17} thick />
    </g>
  );
};

/* ---------------- the bus ---------------- */

export const Bus: React.FC<{ f: number; x: number; door: number; lamp?: number }> = ({ f, x, door, lamp = 1 }) => {
  const dx = x;
  const glow = 0.7 + 0.3 * lamp;
  return (
    <g transform={`translate(${dx} 0)`}>
      <defs>
        <linearGradient id="busBody" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#26365A" />
          <stop offset="55%" stopColor="#16213A" />
          <stop offset="100%" stopColor="#0B1222" />
        </linearGradient>
        <linearGradient id="busGlass" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#FFE3B0" stopOpacity={0.95} />
          <stop offset="100%" stopColor="#E0A85A" stopOpacity={0.85} />
        </linearGradient>
        <radialGradient id="headGlow">
          <stop offset="0%" stopColor="#FFF3C4" stopOpacity={0.95 * glow} />
          <stop offset="45%" stopColor="#FFC978" stopOpacity={0.4 * glow} />
          <stop offset="100%" stopColor="#FFC978" stopOpacity={0} />
        </radialGradient>
        <linearGradient id="doorLight" x1="0" y1="0" x2="0" y2="1">
          <stop offset="0%" stopColor="#FFE3B0" stopOpacity={0.95} />
          <stop offset="100%" stopColor="#C98A3E" stopOpacity={0.7} />
        </linearGradient>
      </defs>

      {/* headlight bloom behind the body */}
      <circle cx={432} cy={1250} r={150} fill="url(#headGlow)" />
      <circle cx={432} cy={1360} r={150} fill="url(#headGlow)" />

      {/* body */}
      <rect x={-600} y={800} width={980} height={640} rx={26} fill="url(#busBody)" stroke="#070B14" strokeWidth={7} />
      <rect x={-600} y={1180} width={980} height={64} fill="#C9A227" opacity={0.85} />
      <rect x={-600} y={1244} width={980} height={10} fill="#0B1222" opacity={0.7} />
      <path d="M 380 820 L 452 856 L 452 1408 L 380 1440 Z" fill="#1C2A44" stroke="#070B14" strokeWidth={6} />
      <path d="M 392 878 L 440 898 L 440 1084 L 392 1104 Z" fill="url(#busGlass)" stroke="#0A0E1A" strokeWidth={4} />
      <rect x={380} y={1398} width={72} height={44} rx={8} fill="#2A3550" />
      <circle cx={430} cy={1436} r={58} fill="#070B14" />
      <circle cx={430} cy={1436} r={26} fill="#2A3550" />

      {/* side windows */}
      {[-560, -370, -180, 10].map((wx, i) => (
        <g key={i}>
          <rect x={wx} y={850} width={160} height={250} rx={10} fill="url(#busGlass)" />
          <rect x={wx} y={850} width={160} height={250} rx={10} fill="#1B2B4A" opacity={0.18} />
          <circle cx={wx + 82} cy={990} r={26} fill="#0B0F1A" opacity={0.45} />
          <rect x={wx + 54} y={1020} width={56} height={62} rx={18} fill="#0B0F1A" opacity={0.45} />
          <rect x={wx} y={850} width={160} height={250} rx={10} fill="none" stroke="#0A0E1A" strokeWidth={6} />
        </g>
      ))}

      {/* front windshield and destination */}
      <rect x={300} y={850} width={80} height={240} rx={12} fill="url(#busGlass)" />
      <rect x={300} y={850} width={80} height={240} rx={12} fill="#1B2B4A" opacity={0.15} />
      <rect x={300} y={850} width={80} height={240} rx={12} fill="none" stroke="#0A0E1A" strokeWidth={6} />
      <rect x={286} y={812} width={92} height={30} rx={5} fill="#0A0E1A" />
      <text x={332} y={834} textAnchor="middle" fontFamily={FONT.ui} fontSize={18} fill="#FFC978" letterSpacing={2}>09</text>

      {/* door opening and sliding panel */}
      <rect x={180} y={1040} width={112} height={400} fill="url(#doorLight)" />
      <rect x={180} y={1040} width={112} height={400} fill="none" stroke="#0A0E1A" strokeWidth={6} />
      <rect x={180 - 112 * (1 - door)} y={1040} width={112} height={400} fill="#1A2742" stroke="#0A0E1A" strokeWidth={6} />
      <rect x={180 - 112 * (1 - door)} y={1040} width={112} height={18} fill="#C9A227" opacity={0.5} />
      <ellipse cx={236} cy={1500} rx={150} ry={36} fill="#FFC978" opacity={0.16} />
      <polygon points="180,1440 292,1440 352,1500 120,1500" fill="url(#doorLight)" opacity={0.16} />

      {/* wheels */}
      <circle cx={-420} cy={1440} r={62} fill="#070B14" />
      <circle cx={-420} cy={1440} r={30} fill="#2A3550" />
      <circle cx={170} cy={1440} r={62} fill="#070B14" />
      <circle cx={170} cy={1440} r={30} fill="#2A3550" />

      {/* headlights */}
      <circle cx={432} cy={1250} r={24} fill="#FFF3C4" />
      <circle cx={432} cy={1250} r={12} fill="#FFFFFF" />
      <circle cx={432} cy={1360} r={24} fill="#FFF3C4" />
      <circle cx={432} cy={1360} r={12} fill="#FFFFFF" />

      {/* contact shadow */}
      <ellipse cx={-80} cy={1502} rx={560} ry={24} fill="#000" opacity={0.45} />
    </g>
  );
};

/* ---------------- inside the bus ---------------- */

const DRIVER: Look = {
  skin: '#C98E68',
  skinShade: '#B07A58',
  hand: '#C98E68',
  jacket: '#16213A',
  jacketShade: '#0E1728',
  accent: '#C9A227',
  limb: '#16213A',
  line: '#05070D',
  shoe: '#0A0E1A',
  face: '#1D2033',
  hair: '#1E1418',
};

export const BusInterior: React.FC<{ f: number; driver: number }> = ({ f, driver }) => (
  <g>
    <defs>
      <linearGradient id="inWin" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0%" stopColor="#0A1630" />
        <stop offset="100%" stopColor="#16305A" />
      </linearGradient>
      <clipPath id="winClip">
        <rect x={60} y={160} width={960} height={1040} rx={40} />
      </clipPath>
      <clipPath id="mirrorClip">
        <rect x={704} y={124} width={272} height={182} rx={26} />
      </clipPath>
      <radialGradient id="mirrorGlow">
        <stop offset="0%" stopColor="#FFC978" stopOpacity={0.35} />
        <stop offset="100%" stopColor="#FFC978" stopOpacity={0} />
      </radialGradient>
      <filter id="inSoft" x="-20%" y="-20%" width="140%" height="140%">
        <feGaussianBlur stdDeviation={5} />
      </filter>
    </defs>

    <rect width={1080} height={1920} fill="#080B14" />

    {/* window */}
    <rect x={60} y={160} width={960} height={1040} rx={40} fill="url(#inWin)" />
    <g clipPath="url(#winClip)">
      <Rain f={f} count={95} opacity={0.5} seed={51} />
      {[0, 1, 2, 3].map((i) => {
        const px = ((f * (2.1 + i * 0.35) + i * 280) % 1400) - 220;
        return <ellipse key={i} cx={px} cy={380 + i * 190} rx={95} ry={24} fill="#FFC978" opacity={0.16} filter="url(#inSoft)" />;
      })}
      <rect x={0} y={160} width={1080} height={1040} fill="#0A0E1A" opacity={0.18} />
    </g>
    <rect x={60} y={160} width={960} height={1040} rx={40} fill="none" stroke="#1D2A44" strokeWidth={16} />
    <rect x={340} y={160} width={20} height={1040} fill="#0A0E1A" />
    <rect x={700} y={160} width={20} height={1040} fill="#0A0E1A" />

    {/* ceiling lights */}
    <rect x={0} y={0} width={1080} height={160} fill="#0A0E1A" />
    <rect x={120} y={44} width={840} height={16} rx={8} fill="#FFD9A0" opacity={0.9} />
    <rect x={120} y={60} width={840} height={70} fill="#FFD9A0" opacity={0.05} />

    {/* seats */}
    {[0, 1, 2, 3].map((i) => (
      <g key={i}>
        <rect x={30 + i * 270} y={1250} width={224} height={260} rx={22} fill="#1B2B4A" stroke="#0A0E1A" strokeWidth={6} />
        <rect x={30 + i * 270} y={1250} width={224} height={38} rx={18} fill="#2A3E63" />
      </g>
    ))}
    <rect x={0} y={1480} width={1080} height={440} fill="#080B14" />

    {/* strap and ring */}
    <line x1={380} y1={160} x2={380} y2={843} stroke="#C9A227" strokeWidth={10} />
    <circle cx={378} cy={877} r={32} fill="none" stroke="#E9C46A" strokeWidth={12} />

    {/* rearview mirror */}
    <line x1={840} y1={110} x2={840} y2={56} stroke="#1D2A44" strokeWidth={12} />
    <rect x={690} y={110} width={300} height={210} rx={32} fill="#05070D" stroke="#2A3550" strokeWidth={10} />
    <g clipPath="url(#mirrorClip)">
      <rect x={704} y={124} width={272} height={182} fill="#0D1424" />
      <circle cx={840} cy={214} r={108} fill="url(#mirrorGlow)" />
      <path d="M 712 296 L 792 128" stroke="#BBD3F2" strokeWidth={3} opacity={0.12} />
      {driver > 0.01 ? (
        <g opacity={driver}>
          <Actor
            pose={{ ...basePose, x: 840, y: 339, scale: 0.72, expr: 'tired', look: 0, yaw: 0, armL: { a: 12, b: 8 }, armR: { a: 12, b: 8 } }}
            look={DRIVER}
            shadow={0}
            rimId="flat"
          />
          <path d="M 792 192 Q 792 156 840 156 Q 888 156 888 192 L 892 198 Q 892 206 840 206 Q 788 206 788 198 Z" fill="#16213A" stroke="#05070D" strokeWidth={4} />
          <rect x={786} y={188} width={108} height={9} rx={4} fill="#C9A227" opacity={0.8} />
          <path d="M 800 200 Q 840 208 880 200 L 884 208 Q 840 216 796 208 Z" fill="#0A0E1A" stroke="#05070D" strokeWidth={3} />
        </g>
      ) : null}
    </g>
  </g>
);
