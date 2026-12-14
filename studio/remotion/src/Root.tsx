import React from 'react';
import { Composition } from 'remotion';
import './engine/fonts';
import { STUDIO } from './studio.config';
import { Queue } from './episodes/queue';
import { QueueV3, TOTAL as QUEUE_V3_TOTAL } from './episodes/queue-v3';

export const Root: React.FC = () => {
  const common = { width: STUDIO.width, height: STUDIO.height, fps: STUDIO.fps };
  return (
    <>
      <Composition id="Queue" component={Queue.Main} durationInFrames={Queue.total} {...common} />
      <Composition id="QueueBoard" component={Queue.Board} durationInFrames={Queue.shotCount} {...common} />
      <Composition id="QueueV3" component={QueueV3} durationInFrames={QUEUE_V3_TOTAL} {...common} />
    </>
  );
};
