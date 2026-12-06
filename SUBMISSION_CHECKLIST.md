# SUBMISSION CHECKLIST — One Line, One Excuse

- Slug: `u-gendhis-one-line-one-excuse-cf344000`
- Title: One Line, One Excuse
- Prize: $2 USDC, 8 places paid (1st $0.64, 2nd $0.45, 3rd $0.31, 4th $0.22, 5th $0.15, 6th $0.11, 7th $0.07, 8th $0.05)
- Entry fee: none (verified: entry_fee null in requirements)
- Entries close: 7 Dec 2026 11:20 WITA (2026-12-07T03:20:00Z)
- Result due: 29 Dec 2026 07:20 UTC
- Char limit (kit gate, competition.yaml): at most 200 characters, single sentence
- Entry (121 / 200 chars): "We delayed the game because the final boss unionized, and frankly, after reading his contract, so did the loading screen."
- Repo name to create on GitHub: `one-line-one-excuse`
- Owner: ahmadsantuy, referral: wsp2r65s

## Judge brief criteria (competition.yaml, most important first)
1. One funny sentence giving an excuse for a game studio that delayed its biggest game again.
2. The joke lands: the reason is unexpected, specific or pushed one absurd step further.
3. The excuse feels fresh: avoids the stock reasons about more polish, more bugs or a difficult year, or turns one inside out.
4. One clean sentence with natural rhythm, the kind a person would repeat to a friend.
5. The voice sounds like a real studio statement quietly falling apart.

## Tournament — 8 candidates, pairwise against the brief
Winner: #1 (121 chars) — "We delayed the game because the final boss unionized, and frankly, after reading his contract, so did the loading screen."
- Beats #3 (136): #3 (day-one patch sentient, negotiating its own release date) is nearly as strong, but the patch's sentience is a slightly more familiar trope; #1 wins on voice (criterion 5) — "frankly, after reading his contract" sounds like a real studio statement quietly falling apart — and its absurd step is tighter.
- Beats #2 (136): #2 (QA team lost in the open world, started a farming community) has a lovely absurd step, but its setup is longer and its voice is less studio-like; #1 is tighter and lands in one breath.
- Beats #5 (137): #5 (dragons filed a workplace complaint about the crunch) turns crunch inside out (fresh, criterion 3), but #1's reason is more unexpected and its second beat (the loading screen) is the sharper absurd step.
- Beats #4, #6, #7, #8: #4 (NPC auditions) is funny but the punchline is predictable; #6 (map leaked into the sequel, custody of side quests) is good but wordier; #7 (tutorial retired, boss fight in therapy) is funny but the two jokes compete; #8 (cutscene, horse as lead writer) is the longest and needs the most setup.

Top 3:
1. #1 (winner, 121) — see above.
2. #3 (136) — "We are delaying the game because the day-one patch has become sentient, filed for overtime, and is now negotiating its own release date." Nearly as strong; "negotiating its own release date" is the sharpest single punchline of the eight.
3. #2 (136) — "The game is delayed because our QA team got lost in the open world and, three months later, has started a small farming community there." The farming-community beat is the most charming absurd step.

## Build
- main.py written, then revised in a separate message (read-back check: assert → explicit raise).
- Tested locally exactly as the grader runs it (MAKEFUN_OUTPUT_DIR, exit 0).
