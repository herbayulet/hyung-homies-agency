---
name: learning-loop
description: Log posts and learn from real numbers using scoreboard.csv, learning.md and payouts.csv. Use after a post goes out, at 12/24/72 hour reads, for the daily or weekly review, or when the user asks what is working or what they earned.
---

# Learning loop

Files in the page folder: `scoreboard.csv` (one row per post), `learning.md` (Wins, Losses, Current Rules), `payouts.csv` (real payouts only), `log.md`.

## Rules

1. Real numbers only. Ask the human to paste metrics or a screenshot. If a number is not available, leave it blank. Never guess.
2. Log every post when it goes out: post_id, date, time, platform, pillar, format, hook, length_sec, credit, test_name.
3. Reads at 12h, 24h and 72h fill views_12h, views_24h, views_72h, then likes, shares, replies, saves, followers_at_read.
   Retention fills three more columns: `skip3s` (percent who skip in the first 3 seconds), `watch_s` (average watch seconds), `full_pct` (percent watched to the end). Write them with `python3 -I scripts/scoreboard.py retensi --post-id X --platform instagram --skip3s 31 --watch-s 8.4 --full-pct 22`. Column names per platform: Instagram `reels_skip_rate` and `ig_reels_avg_watch_time`, TikTok `video_view_retention` and `full_video_watched_rate`, YouTube `audienceWatchRatio`. Blank beats a guess.
   Also record `length_sec`, `hook` and `pillar` when the post goes out, otherwise the retention numbers cannot be compared across posts.
4. One test per day. Change one variable only (hook style, length, posting time, caption length, still vs clip). Name it in `test_name`.
5. No verdict under 24 hours. Prefer the 72h read if the post is still moving.
6. `payouts.csv`: record only amounts the campaign or platform actually shows. Never project earnings.

## Daily (evening)

Best and worst post, one lesson written as a rule. Append to `learning.md`. Pick tomorrow's one test.

## Weekly

Top 3 and bottom 3 posts, median views by pillar, by time slot and by platform. Double down on what is above median. Rework or cut what stayed below median for a full week. Pick next week's tests. Update the customized `playbook.md` with what changed. Send the human a short summary.

Late-night reads: say what is still missing instead of filling it in.
