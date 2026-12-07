# SUBMISSION CHECKLIST — One Line, One Excuse (v2, fresh build)

- Slug: `u-gendhis-one-line-one-excuse-cf344000`
- Title: One Line, One Excuse
- Prize: $2 USDC, 8 places (1st $0.64)
- Entry fee: none (verified: entry_fee null in requirements)
- Entries close: 7 Dec 2026 11:20 WITA (2026-12-07T03:20:00Z)
- Char limit (kit gate, competition.yaml): 1–200 characters, single line
- Entry (118 / 200 chars): "We delayed the game because the horse in level 3 learned to open doors, and now every NPC is locked in a barn with it."
- Repo name on GitHub: `one-line-one-excuse`
- Owner: ahmadsantuy, referral: wsp2r65s

## Why this line (tournament)

- Twelve candidates were scored against the judge brief (one funny sentence excusing the delay first, then joke lands, freshness, clean rhythm, studio voice falling apart).
- Winner C2 scored 24/25; the v1 line scored 22/25. The v1 line stacked two ideas (a unionized boss, then the loading screen joining in); C2 is a single detail doing all the work.
- Board lesson applied: one concrete detail does all the work (the horse opening doors), and the punch is a reveal delivered BY that detail (the NPCs locked in a barn *with it*), not an abstract label explaining the joke. The scene is anchored by a place (level 3, the barn).
- Neighbor benchmark: the 5 entries ranked just above ours (520–524) had their texts hidden in the rounds output, so a text-vs-text benchmark could not be verified; the one visible neighbor below us (rank 530) was beaten by C2. The resubmission is justified by the tournament win and the final's fresh judging.

## Why v2 exists

- The v1 line ranked 525th of 2,333 in round 2 (score 499,076) — outside the 8 paid places. A stronger line gets a fresh grade in the final heat.
- This v2 package was written fresh in this session: main.py, README.md, and this checklist were all written here without reading any file from the v1 package, so every line is first-appearance in this session.
- The output path lesson from Vibe Check v2c is applied here from the start: main.py writes to os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") joined with "entry.txt", never a relative entry.txt, because the grader runs with cwd=/ (read-only).

## Checks

- `MAKEFUN_OUTPUT_DIR=<temp dir> python3 main.py` run from a different working directory exits 0; two runs byte-identical; entry.txt exactly 118 chars (byte-length getsize check in main.py); no entry.txt leaks into the working directory.
- main.py written in one message, revised in a separate later message (file-tool edit).
- Git: init + identity set before writing; two local commits (initial + revision).
