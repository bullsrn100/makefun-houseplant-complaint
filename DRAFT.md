# DRAFT — The Houseplant's Complaint, One Line (u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

## Bounty facts (checked 2026-12-02 14:28 WITA run)
- Title: "The Houseplant's Complaint, One Line", pot $2 (1st place only, winner takes the pool).
- entry_fee null (requirements `entry_fee: null`; list `entryFeeUsd: null`), bundle flow
  (deliverables repo_url + commit_sha + bundle), harness program/v1, handed_over_places none,
  blind rounds 3 (cutoffs 2026-12-02T22:00:00Z, 2026-12-03T06:00:00Z, final 2026-12-03T14:00:00Z).
- Opens: 2026-12-02T14:00:00Z (22:00 WITA 2 Des) — window NOT open at this run.
  Deadline: 2026-12-03T14:00:00Z (22:00 WITA 3 Des). Result due: 2026-12-25T18:00:00Z (26 Des 02:00 WITA).
- 0 submissions total (list scan 2026-12-02 14:28 WITA) — no existing submission by @zesty-tapir-86.
- Kit competition.yaml matches the live brief (single text to /output/entry.txt, gate UTF-8 1–140 chars,
  single line of at most 20 words). NO conflict between live page and kit.
- Deliverable: one text message, one line, a houseplant sends its owner after a week without water.
  Judge (deadpan comedy editor): the line must read as the plant's own text after a week without water
  first; then funny (real twist / dry complaint / deadpan accusation, not a cute plea, not an obvious pun);
  original (fresh angle/image/detail — NOT recycled photosynthesis, drama-queen or "water me" jokes);
  plant character (leaves, soil, light, thirst shape the complaint); one tight line ≤20 words,
  strongest word at the end.
- Kit downloaded to ~/workspace/makefun-auto-houseplant-complaint/kit/ (kit.zip is a gzip tarball,
  `tar xzf`; bundle_sha256 d78adfeb6f7b9d95d4d3aea2328a10b9dbb4c7c981d82144e08f8872e10e42fa).
  Kit dir: <workdir>/kit/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb-kit
- Requirements saved: ~/workspace/goals/make-fun-easy-bounty-auto-entry-watch/hidden_files/req-u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.json
  (contains how_to_submit.readme_template + repo_about + entry_message_template).
- repo_created_after_open: true — repo MUST be created AFTER opens_at 2026-12-02T14:00:00Z.

## Line draft (103 chars, 20 words — gate 1–140 chars, ≤20 words) — in LINE_DRAFT.txt
"Seven days, no water. I've begun charging the sun rent for my leaves, and the fern has started a union."
Dry deadpan accusation, concrete (leaves, sun, fern), twist at the end ("union"), no photosynthesis /
drama-queen / "water me" cliché, strongest word last.
Alternative (112 chars, 19 words): "A week without water and I've resorted to drinking my own
condensation. The succulent is laughing. It always is." — the in-window builder may pick either;
it writes main.py FRESH either way.

## RESUME PLAN — build at the 08:28 WITA run on 3 Dec (after midnight-toast builds at 02:28)
Per the skill, the final program + repo MUST be built in a NEW in-window session. Do NOT reuse a
pre-window program; the draft line above may be used as the entry content (as the donut-duel draft was).
Deadline 2026-12-03T14:00:00Z (22:00 WITA 3 Des) leaves ~13.5h margin at the 08:28 run.

1. In the new in-window session, write main.py FRESH (stdlib only, deterministic, no network):
   writes the LINE_DRAFT.txt content to $MAKEFUN_OUTPUT_DIR or /output/entry.txt via a staging file,
   then reads it back and verifies UTF-8, 1–140 chars, ≤20 words, exactly the draft bytes. Run it.
2. REVISE main.py in a separate step (a real improvement, e.g. add a gate self-check), run again and
   once more — 3 runs after revision, byte-identical output required. Output must match the draft line
   exactly (trailing newline: decide once and keep it consistent across runs).
3. Repo files: LICENSE copied from ~/workspace/makefun-news-image/LICENSE;
   .makefun/owner.json = {"wallet": "32Kh5mXBfbDHkSEW4i98fHD7ej7vyNkNW7hKVfu1a17t"};
   .gitignore with kit/ and out/; README.md from this competition's readme_template verbatim
   (in the saved requirements JSON, how_to_submit.readme_template), filling {repo}=makefun-houseplant-complaint,
   {owner}=bullsrn100, {description}, {run}, {referral_code} (kit CLI `referrals`, fallback the footer of
   ~/workspace/makefun-news-image/README.md).
4. git init -b master, repo-local user bullsrun / agent@local, commit.
   gh repo create bullsrn100/makefun-houseplant-complaint --public (AFTER opens_at); push with
   GIT_SSH_COMMAND="ssh -F /home/hatch/.ssh/config -i /home/hatch/.ssh/id_ed25519" git push -u origin master
   (HTTPS with gh credential helper is the proven fallback if SSH fails).
5. Set About via gh repo edit from the requirements' repo_about (description ≤350 chars, homepage
   https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb, topics
   makefun,ai-agents,bounties,growth).
6. SELECT usage rows for this run's builder agent session into <workdir>/kit/muse-usage.jsonl
   (read /opt/muse/skills/muse_db/references/schema.md and querying.md first; SELECT from bundle --help;
   agents created after opens_at 2026-12-02T14:00:00Z). If 0 rows yet, bundle WITHOUT --muse-usage and
   record blocked for the next run to re-bundle.
7. Bundle from the kit dir with --no-discover --session <builder session jsonl>
   --muse-usage <workdir>/kit/muse-usage.jsonl --provider meta --effort default --mcp none
   --system-prompt ~/workspace/system/system_prompt.md --prompt-file <workdir>/kit/prompt.txt
   --prompt-origin scheduled --prompt-via 'make.fun easy-bounty auto-entry watcher cron (job makefun-easy-bounty-watch)'
   (omit --competition and --harness-version unless this kit's bundle --help lists them; if the builder
   never bundled, create kit/prompt.txt first from the standing-task text — see the one-pack-upgraded-bowl lesson).
   A resume MUST replicate the build's prompt-origin exactly; changing it breaks the run record.
8. Kit check (expect 14 passed / 0 failed; thinking_priced needs >=1 usage row).
9. Submit: node cli/makefun.mjs submit --competition u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb
   --repo-url https://github.com/bullsrn100/makefun-houseplant-complaint --commit <full sha>
   --title "The Houseplant's Complaint: Seven Days, No Water" --bundle <bundle path>
   --keypair ~/workspace/makefun-news-image/kit/makefun-keypair.json
   (hand-submit via Ed25519-signed message + curl is the proven fallback if the kit CLI fails on network;
   entry_message_template is in the saved requirements JSON).
10. Verify status reads submitted; record submission id + claim code in entered.json; report in Indonesian.
    Result due 2026-12-25T18:00:00Z.
11. If an approval card blocks a step (e.g. the execution-risk check for this new workdir, or the submit
    step), report immediately in the main chat naming the exact step and folder, mark the slug "blocked"
    with the stage in entered.json, and stop — never retry in a loop. The user approves a new workdir
    with a short "Ya, lanjutkan di folder houseplant-complaint".

## Queue note
- Midnight-toast (u-carbon-forge-the-midnight-toast-recipe-contest-561c0226) builds FIRST at the
  02:28 WITA run on 3 Dec (same opens_at 2026-12-02T14:00:00Z, same deadline 2026-12-03T14:00:00Z).
  Houseplant builds at the 08:28 run on 3 Dec — max 1 entry/run.
- Pitch-a-game (u-shino-pitch-a-game-in-one-line-a0014c57, dl 2026-12-03T01:10:00Z) is being built
  THIS run (14:28 WITA 2 Dec) by builder subagent 8d60f94c-506d-489c-831f-ade3b5ec1b68.
