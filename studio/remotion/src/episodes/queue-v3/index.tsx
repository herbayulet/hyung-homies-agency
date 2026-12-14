import React from 'react';
import { AbsoluteFill, Audio, Img, staticFile, useCurrentFrame } from 'remotion';
import { clamp, easeInOut, lerp } from '../../engine/anim';
import { FONT } from '../../engine/fonts';
import { W } from '../../studio.config';
import { Rain } from '../queue/set';
import { Caption as CaptionDef, PANELS, Panel, TOTAL } from './panels';

export { TOTAL };

const RainLayer: React.FC<{ f: number; seed: number }> = ({ f, seed }) => (
  <svg width={W} height={1920} style={{ position: 'absolute', inset: 0, pointerEvents: 'none' }}>
    <Rain f={f} count={70} opacity={0.2} seed={seed} />
    <Rain f={f} count={18} opacity={0.14} seed={seed + 31} thick />
  </svg>
);

const Vignette: React.FC = () => (
  <div
    style={{
      position: 'absolute',
      inset: 0,
      pointerEvents: 'none',
      background: 'radial-gradient(ellipse at 50% 45%, rgba(0,0,0,0) 52%, rgba(0,0,0,0.55) 100%)',
    }}
  />
);

const Caption: React.FC<{ f: number; c: CaptionDef }> = ({ f, c }) => {
  const o = clamp((f - c.start) / 5) * clamp((c.end - f) / 6);
  if (o <= 0.01) return null;
  return (
    <div
      style={{
        position: 'absolute',
        left: 0,
        right: 0,
        top: 1600,
        opacity: o,
        textAlign: 'center',
        fontFamily: FONT.title,
      }}
    >
      <div style={{ fontFamily: FONT.ui, fontSize: 24, letterSpacing: 5, color: '#E9C46A', fontWeight: 400 }}>
        {c.who.toUpperCase()}
      </div>
      <div
        style={{
          marginTop: 10,
          fontSize: 48,
          fontWeight: 800,
          color: '#FFFFFF',
          letterSpacing: -0.5,
          textShadow: '0 3px 0 #0A0C14, 0 -3px 0 #0A0C14, 3px 0 0 #0A0C14, -3px 0 0 #0A0C14, 0 6px 18px rgba(0,0,0,0.8)',
        }}
      >
        {c.text}
      </div>
    </div>
  );
};

const Hook: React.FC<{ f: number }> = ({ f }) => {
  if (f > 112) return null;
  const inP = clamp(f / 7);
  const out = clamp((f - 92) / 20);
  const scale = 0.9 + 0.1 * (1 - Math.pow(1 - inP, 3));
  const o = 1 - out;
  return (
    <div
      style={{
        position: 'absolute',
        left: 0,
        right: 0,
        top: 150 - 60 * out,
        textAlign: 'center',
        fontFamily: FONT.title,
        opacity: o,
        transform: `scale(${scale})`,
        transformOrigin: '50% 40%',
      }}
    >
      <div style={{ fontSize: 78, fontWeight: 800, color: '#FFFFFF', letterSpacing: -2, textShadow: '0 4px 0 #0A0C14, 0 -4px 0 #0A0C14, 4px 0 0 #0A0C14, -4px 0 0 #0A0C14, 0 10px 30px rgba(0,0,0,0.8)' }}>
        JANGAN PERCAYA
      </div>
      <div style={{ marginTop: 6, fontSize: 78, fontWeight: 800, color: '#FFC978', letterSpacing: -2, textShadow: '0 4px 0 #0A0C14, 0 -4px 0 #0A0C14, 4px 0 0 #0A0C14, -4px 0 0 #0A0C14, 0 10px 30px rgba(0,0,0,0.8)' }}>
        ORANG DI HALTE.
      </div>
    </div>
  );
};

const EndCard: React.FC<{ f: number }> = ({ f }) => {
  const o = (start: number) => clamp((f - start) / 10);
  return (
    <AbsoluteFill style={{ backgroundColor: '#05060D', fontFamily: FONT.title }}>
      <div style={{ position: 'absolute', left: 0, right: 0, top: 640, textAlign: 'center' }}>
        <div style={{ fontSize: 104, fontWeight: 800, color: '#FFFFFF', letterSpacing: -2, opacity: o(3) }}>JANGAN NIPU</div>
        <div style={{ marginTop: 10, fontSize: 104, fontWeight: 800, color: '#FFC978', letterSpacing: -2, opacity: o(10) }}>ORANG YANG</div>
        <div style={{ marginTop: 10, fontSize: 104, fontWeight: 800, color: '#FFC978', letterSpacing: -2, opacity: o(17) }}>PEGANG SETIR.</div>
        <div style={{ width: 340, height: 6, margin: '46px auto 0', backgroundColor: '#E9C46A', opacity: o(24) * 0.8, borderRadius: 3 }} />
        <div style={{ marginTop: 44, fontFamily: FONT.ui, fontSize: 30, letterSpacing: 12, color: '#F1E7D4', opacity: o(30) }}>HYUNG HOMIES</div>
        <div style={{ marginTop: 44, fontFamily: FONT.ui, fontSize: 20, letterSpacing: 4, color: '#8FA6C8', opacity: o(38) }}>EPISODE 2: TAMU TAK DIUNDANG</div>
        <div style={{ marginTop: 12, fontFamily: FONT.ui, fontSize: 16, letterSpacing: 3, color: '#5F708F', opacity: o(46) }}>BESOK</div>
      </div>
    </AbsoluteFill>
  );
};

const PanelView: React.FC<{ p: Panel; gf: number }> = ({ p, gf }) => {
  const f = gf - p.from;
  const t = clamp(f / Math.max(1, p.dur - 1));
  const e = easeInOut(t);
  const cx = lerp(p.cam[0].x, p.cam[1].x, e);
  const cy = lerp(p.cam[0].y, p.cam[1].y, e);
  const s = lerp(p.cam[0].s, p.cam[1].s, e);
  const h = 1080 / p.ratio;
  const top = 960 - h / 2;
  const dx = (cx - 540) * 0.12;
  const dy = (cy - 960) * 0.12;
  const bgDx = (cx - 540) * 0.5;
  const bgDy = (cy - 960) * 0.5;
  return (
    <AbsoluteFill style={{ backgroundColor: '#05060D', overflow: 'hidden' }}>
      <Img
        src={staticFile(p.src)}
        style={{
          position: 'absolute',
          width: 1080,
          height: 1920,
          objectFit: 'cover',
          filter: 'blur(30px) brightness(0.42) saturate(0.9)',
          transform: `scale(1.2) translate(${-bgDx}px, ${-bgDy}px)`,
        }}
      />
      <div
        style={{
          position: 'absolute',
          left: 0,
          top,
          width: 1080,
          height: h,
          overflow: 'hidden',
          boxShadow: '0 26px 70px rgba(0,0,0,0.6)',
        }}
      >
        <Img
          src={staticFile(p.src)}
          style={{
            width: 1080,
            height: h,
            transform: `scale(${s}) translate(${-dx}px, ${-dy}px)`,
            transformOrigin: 'center',
          }}
        />
      </div>
      {p.exterior ? <RainLayer f={gf} seed={p.seed ?? 3} /> : null}
      <Vignette />
      {p.captions?.map((c, i) => (
        <Caption key={i} f={f} c={c} />
      ))}
    </AbsoluteFill>
  );
};

export const QueueV3: React.FC = () => {
  const f = useCurrentFrame();
  const panel = PANELS.find((p) => f >= p.from && f < p.from + p.dur) ?? PANELS[PANELS.length - 1];
  return (
    <AbsoluteFill style={{ backgroundColor: '#05060D' }}>
      {panel.endcard ? <EndCard f={f - panel.from} /> : <PanelView p={panel} gf={f} />}
      {f <= panel.dur && panel.id === 'P1' ? <Hook f={f} /> : null}
      <Audio src={staticFile('audio/v3/mix.wav')} />
    </AbsoluteFill>
  );
};
