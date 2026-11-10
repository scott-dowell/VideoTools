# Changelog

All notable changes to this project will be documented in this file.

The format is based on Keep a Changelog.

## [Unreleased]

- Add an "Auto-scan for new files" folder-action toggle that can append newly discovered stable files between queue items during an active conversion run without resetting pending work.
- Use a shared conversion DB path across checkouts/worktrees by default, with optional `VC_DB_PATH` override and legacy DB migration, and harden startup ffmpeg/ffprobe bin resolution via optional `VC_FFMPEG_BIN_DIR`.
- #54 Canonicalize the SQLite database to `%LOCALAPPDATA%\VideoTools\conversions.db` and rename stale worktree copies to `*.legacy-disabled` so only one shared DB is opened.
- #53 Fix ffprobe resolution on stale Windows PATH by detecting FFmpeg install locations at startup and prepending the correct bin directory before launching subprocesses.
- Add hidden detached local Windows startup for the Flask app with a LISTEN-only port guard and user Run-key registration, without any Cloudflare tunnel or public hosting config.
- #48 Split dashboard stat cards into side-by-side Filtered vs Total values (Total files, Converted, Space saved, Session savings, Failed), wire live dual-scope updates on filter/search changes, and align card spacing/icon treatment for consistent header-to-progress layout.
- #47 Make Bitrate + Duration bucketing use the exact bitrate source shown in queue rows (`source_bitrate_kbps` when present, fallback computed bitrate) so visible bitrate groups sort shortest-first consistently.
- #46 Make Bitrate + Duration grouping use the same rounded bitrate bucket shown in the queue (for example 2.4 Mbps), then apply shortest-duration-first within each visible bucket.
- #45 Commit pending workspace batch: add fixed Bitrate + Duration queue sort (highest bitrate then shortest duration with locked direction), wire pretrim setting updates, and include mtime-mismatch investigation scripts/tests/docs.
- Add pretrim_to_video_end toggle to the Settings dialog so users can enable 'Remove trailing padding after video ends' (stream-copy to video endpoint) directly in the UI instead of editing settings.json.
- Enable pretrim_to_video_end by default in settings to remove trailing padding and junk after video stream ends, improving source file reliability before conversion.
- #44 Compress step-progress indicators to 2-column grid layout so the Current Job card height stays within viewport bounds and the bottom progress strip remains visible without scrolling.
- #43 Normalize queue path keys so done rows do not remain pending when the browser receives later scan/hash updates with different slash or case variants for the same file.
- #42 Add subtle bottom padding to the main dashboard content wrapper so the lower card edges do not feel flush with the viewport border.
- #41 Prevent queue-card bottom clipping by stabilizing right-panel split layout: reduce hard minimum height pressure, and clamp restored/resized Current Job panel height to viewport bounds.
- #40 Keep stat cards equal height by using full-height card layout and move Session card in-progress estimate text into the right-side meta stack so card line-count stays consistent.
- #39 Include source_mtime in the scanner's batch DB status lookup, then hash-verify only true mtime-mismatch files and sync DB mtime on match so re-downloaded files resolve as done without repeated hash passes.
- #38 Add .ogm and .ogv to the recognised video extension set so OGM/OGV files appear in the conversion queue after a scan.
- #37 Keep Start Conversion enabled after DB Load by preserving queue-driven UI state during async folder-path validation and reusing the shared queue-state refresh in the Load flow.
- #36 Preserve external subtitle sidecars from the original source folder during anime-mode MKV remux so .ass/.ssa/.srt files survive the temp-intermediate path.
- #35 Add an opt-in pretrim-to-video-end repair step (settings/API + converter wiring + tests) so padded-tail sources can be stream-copied to real video end before conversion while keeping integrity validation strict.
- #34 Avoid false failure on MP4 subtitle-injection outputs by keeping strict video-duration checks while skipping the audio-vs-video tail alignment rejection for valid sidecar subtitle merges.
- #33 Keep cached pending rows in scanner hash reconciliation so stale in-place anime shadow rows collapse back to done instead of resurfacing as pending.
- #32 Right-align the queue table Output and Saved headers so they match their numeric column content.
- #31 Prevent false DONE results on truncated outputs by validating video duration separately from audio/container duration, blocking source replacement until temp-output integrity checks pass, and automatically preserving failed temp artifacts for investigation.
- Update the estimate step to use video-only samples from the middle of the first and last thirds, with non-video payload treated as passthrough for more stable anime-heavy predictions.
- #30 Batch phase-3 probe-result DB writes in a single transaction path so scanning no longer commits probe metadata one file at a time.
- #29 Fix repeated probing of unchanged pending files by skipping hash/probe when complete probe metadata is already cached for the latest DB record.
- #28 Batch hash-phase DB lookups and coalesce hash progress/row UI updates so hash matching remains accurate without per-file DB round-trips and constant queue repaint churn.
- #27 Add per-folder scan timing telemetry, remove phase-1 per-file output/fingerprint DB fallback lookups, and switch scan-strip indeterminate animation to a smooth shimmer to avoid bouncing during large-folder scans.
- #26 Smooth phase-1 scan-strip updates by showing the currently scanned folder from scan-progress events and throttling label/animation resets to reduce jerky UI motion.
- #25 Speed up phase-1 scanning by deferring hash reads to the hash phase, caching per-directory sidecar lookups, and emitting scan-progress heartbeat events so large-folder scans no longer appear to hang.
- #24 Remove the duplicate inline "Use This Folder" action in the browse list, keep a single footer confirm action, and auto-select the current folder on browse load.
- #23 Keep Controls-card folder actions enabled for remembered valid paths and disable them only when the selected path is missing or invalid.
- #22 Make the folder browser modal selection-only and move Scan/Load/Clean up/Analyse/Prep actions into the Controls card so folder selection and execution are separated.
- #21 Retry anime-mode conversions without subtitle streams when muxing produces a truncated output, and add a regression test for the subtitle-drop fallback.
- #20 Fix sidecar subtitle translation reliability by adding provider fallback and fail-fast checks so `.en.srt` generation no longer silently writes untranslated French output.
- #19 Simplify subtitle translation workflow to produce only `.en.srt` sidecars from source MKV subtitle tracks, plus a quick usage doc for repeatable runs.
- #18 Wire batch accept/discard endpoints into the Details modal UI with collapsible results panel, per-file action controls, and client handlers for single-file and batch-wide operations.
- #17 Add batch preview discard/accept-all actions with shared single-file commit/discard helpers, persisted replace-state transitions, and mixed-result failure reporting for batch replacements.
- #16 Add phase-1 batch preview orchestration with per-plan background build/status APIs, persisted preview state transitions, selector-resolution-based per-file apply behavior, and Details modal batch workflow wiring.
- #15 Implement phase-1 batch workflow foundation: persisted batch plan/file-state tables, stream-signature matching helpers, and initial create/get batch plan APIs with unit and route coverage.
- #14 Require phase-by-phase unit test gates in the batch workflow plan, blocking progression to the next phase until current phase tests pass.
- #13 Add a reviewed implementation checklist for multi-file Video Details batch workflow with preview-first apply-same-edits, persistent batch states, and explicit replacement safety constraints.
- #12 Move the Video Details preview actions into a dedicated workflow section and make English stereo test copies keep the other audio tracks while replacing the first English track with a stereo test track.
- #11 Recognize hash-matched done records during scans, clean up shadow pending rows for that path, and update done-row probe metadata in place so converted files do not reappear as pending.
- #4 Normalize changelog format to one bullet line per issue (remove Added/Changed/Fixed grouping).
- #5 Refresh DB/UI metadata immediately after stream-edit accepts (including Output/Saved/%), fail fast on metadata-sync errors, and add subtitle track count as an S column in the queue table.
- #7 Compact the Video Details modal using two-column Video Stream/File sections and auto-probe stream metadata on modal open for faster track editing.
- #8 Make Video Details top fields single-line label/value rows and tighten card spacing so the Video Stream/File sections use less vertical space while staying readable.
- #9 Backfill missing track metadata during folder-browser scans by probing files with incomplete track counts and persisting subtitle track counts so queue rows populate without manual Probe.
- #10 Add queue sorting by V/A/S track counts, including toolbar sort options and Settings default-sort support for those keys.
- #6 Improve savings accuracy by using per-segment source-vs-encoded estimator samples, lower HEVC fast-skip to 500 kbps (normalized), update OCR prepass row chips per-file as each OCR result completes, mark rows as OCR-done at scan time when prior .pgs*.srt sidecars already exist, and remove OCR-generated .pgsN.srt sidecars after successful remux.

## [0.0.001] - 2026-06-13

- #1 Add root changelog with [Unreleased] section and initial project change tracking.
- #2 Adopt versioned release structure and cut first release tag 0.0.001.
- #3 Start in-app versioning at 0.0.001 and show current version in the navbar UI.
- Baseline release bundle (pre-issue breakdown): queue filtered x/y header count, backend/frontend savings status field alignment, subtitle preview support, failed-conversion review tooling, and related test coverage updates.

[Unreleased]: https://github.com/scott-dowell/VideoTools/compare/0.0.001...HEAD
[0.0.001]: https://github.com/scott-dowell/VideoTools/releases/tag/0.0.001
