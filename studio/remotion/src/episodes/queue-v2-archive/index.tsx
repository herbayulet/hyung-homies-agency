import timeline from './timeline.json';
import { Timeline, defineEpisode } from '../../engine/episode';
import { S1, S2, S3, S4, S5, S6, S7, S8 } from './shots';

export const Queue = defineEpisode('the-last-honest-queue', {
  timeline: timeline as unknown as Timeline,
  shots: { S1, S2, S3, S4, S5, S6, S7, S8 },
  bg: '#05060D',
});
