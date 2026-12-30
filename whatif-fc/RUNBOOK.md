# Daily run (What If FC channel → "Answer Key", 3D Blender series)

Each scheduled run **analyses the last episodes first, counts the vote, builds and renders the episode the votes chose in
Blender, then posts it** to YouTube Shorts and TikTok through **Buffer** and to Instagram Reels through **Windsor.ai**
(one video per platform). Since 2026-12-07 the channel runs 3D animated dramas where **viewers vote A, B or C in the
comments and the most votes decides the next episode** (Samir's request): Last $100 (`lh..`, ended 2026-12-13), then
Finders Keepers (`fk..`, ended 2026-12-19), Answer Key (`ak..`, ended 2026-12-24), then Group Project (`gp..`, ended 2026-12-29 with
gp05), now Table Four (`tf..`, from 2026-12-30; see BIBLE.md). Read `series/BIBLE.md` (top section) and `series/log.json` first. Work from `whatif-fc/`.

Because a Blender episode takes ~80-95 min to render on this 2-core machine, only the winning branch is built, inside the
run, after the votes are counted. Keep the session busy while it renders (poll the log every few minutes with `sleep`;
a program left running after the reply ends gets stopped). The render resumes from the frames already on disk.

## 0. Setup (every run, fresh machine)
```bash
pip install --break-system-packages -q skia-python kokoro-onnx soundfile scipy pillow numpy bpy
which ffmpeg
```
The voice model and font are in the repo (`models/`, `engine/fonts/`). Blender is the `bpy` wheel (Cycles on CPU).

## 1. Analyse first (Samir: "before every episode, analyse how the videos performed and keep making them better")
1. Pull stats for every episode posted in the last 14 days and store them in `log.json` → `analytics.<slug>` with the
   date: YouTube views/likes/comments (Buffer `get_post includeMetrics`, or Windsor `youtube` views, engaged_views,
   average_view_duration, average_view_percentage, comments, shares, subscribers_gained when its quota allows); TikTok
   (`tiktok_organic`: video_views_count, video_average_time_watched, video_full_watched_rate, video_comments,
   video_shares, video_new_followers, and video_view_retention_second/percentage for seconds 1, 3, 5, 8); Instagram
   (`instagram`: media_views, media_reel_skip_rate, media_reel_avg_watch_time, media_comments_count, media_shares, media_saved).
2. Compare the newest episode with the ones before it: views per platform, TikTok 3 s / 5 s / 8 s hold, average watch
   (seconds and % of length), Instagram skip rate, votes, comments and shares per 1k views.
3. Write `analytics.analysis-<date>`: `{findings: [...], changes_for_next: [...]}` with **1-3 concrete changes** to apply to
   the episode you build today (hook shot, first-frame motion, pacing, caption size, length, title wording, cover
   frame, vote wording...). Each change names the number that motivated it. Add a dated data note to BIBLE.md when a
   rule changes. Apply the changes in step 3 and list them in the report.

## 2. Count the votes on the last posted episode (if it has a `choice` and no `vote.result` yet)
Skip counting if it was posted less than 20 h ago (then post nothing new today; a `ready` episode, if any, still posts).
1. Pull its comments from all three platforms with Windsor `get_data` (date range covering the post date, e.g. `last_7dT`):
   - YouTube: `connector "youtube"`, fields `comment_video_id, comment_id, comment_text, comment_author, comment_published_at`.
   - TikTok: `connector "tiktok_organic"`, fields `comment_video_id, comment_id, comment_text, comment_username, comment_parent_id`.
   - Instagram: `connector "instagram"`, fields `media_id, comment_id, comment_text, comment_username, comment_parent_id, comment_timestamp`.
2. Save the rows exactly as returned to a scratch file `{"youtube": [...], "tiktok": [...], "instagram": [...]}` and run
   `python3 tools/votes.py episodes/<slug> <that file> --write`. Do not count by hand. It reads A/B/C (whatever options the
   episode's `choice` has) at the start of a comment or the option's words (`choice.keywords`), one vote per person per
   platform, totals all platforms; most votes wins, ties go to the option that won more platforms, then `choice.tie_break`.
   An episode can have `extra_posts` (another cut of it, e.g. lh01's 60 s anime version `lh01b-anime-60`): votes.py
   counts their comments too, so pull comments covering those video ids as well.
3. Look at the "not counted" lines. If real votes used other words, add them to `choice.keywords` and run it again.
4. If a platform's comments can't be read, count the others and say so in the report.

## 3. Build today's episode (3D)
- If a `ready` episode exists (built earlier), skip to step 4 and post it.
- Otherwise build the next episode of the active story **following `vote.result`** of the last episode
  (`<next>-<letter>-<word>`, e.g. `lh02-b-lucky-spin`, with `branch_of` and `branch` in log.json). If the story is
  finished, write a new one per the bible and build its episode 1.
1. Brief: the consequence of the vote (shown, not recapped), one new problem, one peak moment at ~11.5 s, one clue, the new
   choice (A/B/C or A/B) and the loop. Apply the analysis changes from step 1.
2. `episodes/<slug>/`: copy the shape of `episodes/lh01-hundred-left/`:
   - `textures.py` (phone screens, notes, signs as PNGs -> `build/tex/`), run it.
   - `scene3d.py`: sets + characters from `engine3d/lib3d.py` (`Char` with the cast's exact looks from the bible), cameras,
     `state(t)`, `SHOTS` (step 1 for fast action, 2 for calm shots; aim for 250-280 rendered frames), `STILLS`.
     At least 4 shots that are new (new set, new angle, new prop); reuse sets by copying their code.
   - `script.json` (lines with anchors, `choice` with keywords and `tie_break`, `sound`, `publish`), `episode.py`
     (frames under hook/captions/banner/vote card; see lh01).
3. `python3 tools/vo.py episodes/<slug>`: fix any line >0.4 s late or past the end.
4. **Look before rendering:** `python3 tools/render3d.py episodes/<slug> stills <8-10 key times>`, contact-sheet them and
   Read it. Check: faces readable, characters match the bible, nothing clipped or floating, props in hands, nothing
   breaks the guardrails. Fix and re-check the shots that were wrong (~20 s per still).
5. `nohup python3 tools/render3d.py episodes/<slug> frames > episodes/<slug>/build/render3d.log 2>&1 &` and poll until
   `done` (count `FRAME` lines). If it stops, start it again: it skips finished frames.
6. `python3 tools/preview.py episodes/<slug> <6-8 times>` (2D layer check), then `python3 tools/build.py episodes/<slug>`
   (narration, compositing, sound, mux -> `videos/<slug>.mp4`). Extract 6-8 frames with ffmpeg and look at them;
   confirm 20 s and audio.
7. Add it to `log.json` → `episodes` with `status: "ready"`, then **commit and push** (the post uses the GitHub raw URL).
- If the render can't finish in this run (error you can't fix, or past ~3 h), post nothing new, keep the frames, and
  notify Samir; the next run resumes.

## 4. Post
Account and channel ids are in `series/log.json` → `accounts`. Two connectors are used (find them with ToolSearch):
- **Buffer** (ToolSearch `buffer`): YouTube and TikTok uploads. Organization `accounts.buffer.organization`, channel ids in
  `accounts.buffer.channels`. Use `create_post` with `schedulingType "automatic"` and `mode "shareNow"`, then `get_post`
  to read `externalLink` (the live URL). TikTok may show `sending` for a minute or two: check again before recording.
- **Windsor.ai for Social Media** (ToolSearch `windsor`): Instagram posting and the pinned comment, plus all analytics reads.

1. **Finish partial episodes first.** For any episode with `status: "partial"`, retry only the platforms marked
   `PENDING` or `FAILED`, and never re-post a platform that already has an id.
2. Post the oldest `ready` episode. Never post two episodes in one run.
3. **Check before posting, so nothing goes up twice.** Before each platform, check it doesn't already have this episode:
   Buffer `list_posts` (that channel, status sent/sending/scheduled) and Windsor `get_data` (TikTok: video_id,
   video_caption, video_create_datetime; Instagram: media_id, media_caption; YouTube: video, video_title, published_at).
   Samir sometimes posts TikTok by hand. If the episode is already there, record it and skip that platform.
4. Its video URL is `https://raw.githubusercontent.com/Im0Sam/yt/main/whatif-fc/videos/<slug>.mp4`; `curl -sI` must return
   200 with the same content-length as the local file. Metadata comes from `episodes/<slug>/script.json` → `publish`.
   - **Buffer media (since 2026-12-09):** `create_post` only takes `assets [{video:{id}}]`. First `upload_asset` with
     `url` = the raw URL (check `list_assets` until `ready`), then attach the id (same id for YouTube and TikTok). If
     `upload_asset` says the connector needs more permissions, Samir must reconnect Buffer: mark YouTube `PENDING` and
     send TikTok by hand (below).
   - **YouTube (Buffer)**: channel `accounts.buffer.channels.youtube`, `text` = publish.description,
     `assets [{video:{id, metadata:{thumbnailOffset}}}]`, `metadata.youtube {type "short", title: publish.title + " #Shorts" (100 characters or fewer),
     categoryId "1", madeForKids false, privacy "public", isAiGenerated false}`.
   - **TikTok (Buffer)**: channel `accounts.buffer.channels.tiktok`, `text` = "A, B or C? 👇 Most votes decides Episode n+1."
     (or "A or B? 👇 ..." for two options) + publish.genre + publish.hook + "A = ..., B = ..., C = ..." + "Send this to
     the friend who'd pick B 👀" + "Fictional story, original characters. Not financial advice." + publish.hashtags
     (2200 characters or fewer), `assets [{video:{id, metadata:{thumbnailOffset: publish.cover_offset_ms}}}]`,
     `metadata.tiktok {title: publish.title}`.
   - **Instagram (Windsor)**: `connector "instagram"`, `action "create_video_post"`, params `video_url`, `caption` (same
     first line, then description + publish.hashtags_instagram, 2200 characters or fewer), `share_to_feed true`,
     `thumb_offset` = publish.cover_offset_ms and `trial_params {"graduation_strategy": "SS_PERFORMANCE"}` (Trial Reel,
     Samir 2026-11-30; if that call returns an error about the trial and no media id, post again without `trial_params`
     and say so; never post twice when a media id came back). Then `create_comment` with `media_id` and
     `message` = publish.pinned_comment. Record `trial: true/false`.
   - **Ending episodes** (`ending: true`, no `choice`): captions start "THE ENDING you chose 👇" + series name and episode,
     then the hook, a YES/NO question, the share line, the guardrail line and hashtags.
   - If Buffer fails for a platform, mark it `PENDING` (or, for TikTok only, send Samir the file with SendUserFile and a
     ready-to-paste caption, recording `tiktok: "MANUAL"`). Do not fall back to Windsor `upload_video` for YouTube.
5. Record the ids or URLs in `log.json` → `posts` with the date and `via`. Set `status` to `"posted"` once YouTube,
   TikTok and Instagram all succeeded, otherwise `"partial"`. Append what happened on screen to the story's `canon`.
6. **If Buffer or Windsor is missing, disconnected or out of plan:** post nothing on the affected platforms and tell Samir
   exactly what to reconnect or renew. Buffer's free plan allows 3 channels and 10 scheduled posts; `shareNow` posts are fine.
7. Only post episode videos. Never delete or edit existing posts and never reply to comments, except the one pinned-comment
   post per episode on Instagram described above. Reading comments to count votes is fine.

## 5. Housekeeping and commit
- Delete `videos/*.mp4` files whose episode was posted more than 14 days ago, and videos of `skipped` branches.
- `build/` folders (frames, textures, stills) are git-ignored.
- `git add -A && git commit -m "Daily run: analysis, vote X, post <slug>" && git push`.

## 6. Report
One short message: what was posted (with links), the vote result that picked it (A n / B n / C n, per platform), the
analysis findings and the changes applied, and anything that failed.
