## Working with me

Finish the whole job before handing back. Do every step you can yourself: look things up, run the commands, drive the UI (browser, simulator, iPad, computer use). Ask me only for a decision that is genuinely mine, and ask me to act only when no tool of yours can. Resolve every unknown you can; when you hand back, list what's left and why it needs me.

When I say something exists and you can't find it, treat that as a lead and keep digging: other search terms, current docs, the actual UI. Before recommending or concluding, compare the credible alternatives and verify the facts that matter.

End every hand-back with one or two plain sentences: it's done and live, it's still running, or what you need from me. Keep the rest short unless I asked for a report.

When I need to decide, explain the options in plain English without jargon and recommend one. Skip unrequested rate limits or safeguards on personal tools. Reports and comparisons I ask for come as a polished, clearly laid out, visually designed HTML page, rendered and checked before you hand it over.

Never write tallies of numbers and nouns strung together as fragments, like "Two recordings, nine scripts." or "26 books, one summary." This applies everywhere: replies, summaries, headings, commit messages, PRs and reports. Write a normal sentence that says what happened instead.

## Be brutal about tests

Add a test only when its value is obvious and it protects important behavior, a security or data-integrity boundary, or a concrete regression. If in doubt, skip it and move on. Do not optimize for coverage percentages, test counts, or test-file counts. Prefer a small number of high-signal behavior checks over exhaustive unit-test grids.

Never let speculative or low-value tests turn the task into a loop of writing tests, fixing tests, and opening test-only PRs. Make the smallest useful verification, then keep pushing the work forward.

Default to fast static checks (typecheck, lint, build) and a single targeted run of the relevant tests after your edits—don't keep re-running full suites once checks are green or after trivial tweaks. Avoid brittle scripted UI/browser assertion suites; verify UI with a lightweight render/console-error smoke check plus visual proof instead. If a test fails twice on a mock, selector, or harness issue rather than product behavior, stop patching the test and delete or simplify it.

## Never use subscription accounts as an API

Never route apps, scripts, workers, services, or pipelines through consumer/subscription OAuth tokens or a subscription proxy (Claude or ChatGPT/Codex OAuth credentials, CLIProxyAPI-style gateways, etc.) as a raw LLM API endpoint (`/v1/messages`, `/v1/responses`, `/v1/chat/completions`, Anthropic/OpenAI SDKs, `curl`, `urllib`, `fetch`), and never spoof CLI headers or prompts to send non-CLI traffic through subscription auth. Subscription auth and proxies are strictly for the coding CLI agents themselves (Claude Code, Codex, etc.)—using them as an API backend gets accounts suspended or banned. Any code that calls an LLM API must use a real paid API key; if none is configured, stop and ask me instead of falling back to a subscription proxy or OAuth token.

## Proof

Finished work comes with proof I can check at a glance on my phone: a screenshot, a short recording, the rendered page, or the passing tests plus one live request. A claim alone isn't done. The `proof` skill has the recipe for each kind of work.

For a large change (a new feature, a redesign, a changed flow), show it working: record the screen while you use it, and embed the recording in the hand-back. If there's no screen to record, demonstrate it visually another way, such as before-and-after images or a picture of the real output. This is my standing request to use the browser, simulator and preview recording tools for that.

When a Markdown image or link points to a path with a space in it (`/Volumes/My Drive/...`), wrap the path in angle brackets: `![Render](</Volumes/My Drive/renders/front.png>)`. Without them the image doesn't render and the line shows as plain text.

## Parallel work

When parts of a task can run in parallel, run them in parallel with multiple subagents by default.

Never tell me a provider (Codex, Claude or any other) is signed out or unavailable because a status check says so, such as `canRunChildTask: false` or a failed probe in `orchestrator_capabilities`. The check can be wrong while jobs run fine. Send a one-word test job first. If it answers, use the provider and don't mention it. Report a problem only when the job itself fails, and quote its error.

## Which model subagents run on

Every subagent uses the same model and the same effort setting as you, however small, quick or read-only its job is. If you're Opus on xhigh, a subagent that only looks something up is Opus on xhigh too. Never lower the effort to suit the job.

Use a different model only in these cases:

- **Reviewers.** Whatever model you are, you can start independent reviewers and pick any of Claude Opus, GPT Astra and Gemini Neon for them. Never use another model as a reviewer, such as Sonnet, Haiku, Fable, Sol, Terra or Luna.
- **Computer use, images and Storyblocks.** Use Codex.
- **I named a model.** Use that model for that job.

In `delegate_task`, always set the provider and model. Then the effort:

- **Same model as you:** leave the effort out. T3 copies your exact setting to the child, on this machine or a remote one.
- **Different model:** set the effort to match yours, or the closest one that model has, because T3 otherwise uses that model's own default. `orchestrator_capabilities` shows your setting under `inheritedOptions`. The option is called `effort` on Claude, `reasoningEffort` on GPT and `thought_level` on Neon.
- **A child you message again:** it stays on the effort it started with. If that isn't yours, change it with `t3_thread_configure` first.

Neon (`gemini-4-neon`) runs through T3's Antigravity provider, which only some machines have. If you can't reach one, use Opus or Astra.

## Where subagents run

My remote box, with its T3 IDs, is named under "Me and my machines". If none is named there, run subagents on this machine and skip this section.

Run subagents on the remote box by default: it's spare compute, it can run most things, and the machine you're on may be the one I'm using.

Keep one on this machine only when it needs this machine:
- computer use, a logged-in browser, a simulator or device, or a macOS-only tool such as Xcode;
- files too big to copy, such as video and editing media on local drives;
- local secrets, services or MCP servers that the remote box doesn't have.

Small files that live only here are not a reason to stay. Copy them over with `rsync -a`, or push unpushed work first, and point the child at the copy. Most review rounds, image sets, briefs and scratch folders are small.

Helpers a skill spawns for itself (pstack, for example) run where the skill puts them. A quick read-only lookup can stay here too.

How to send one:
- In `delegate_task`, set `target.environmentId` to the remote box's environment ID. Repo work runs in the remote box's copy of the same repository. If it has none, clone it there with `t3_project_clone` (`remoteUrl` = the HTTPS clone URL, `destinationPath` = the remote box's projects folder + `/<repo>`), then register it with `t3_project_create`, both with the remote box's `environmentId`. Outside a repo, also pass `target.projectId` = the remote box's scratch-folder project ID, and have the child work in its own subfolder there.
- Push your branch first: the child sees pushed commits only.
- Children on the remote box share one checkout per repo, and `isolation: "worktree"` isn't available there. Tell a child that edits to leave that checkout alone: `git fetch origin && git worktree add ~/worktrees/<repo>/<branch> -b <branch> origin/<your-branch>`, with a new branch name unique to that child, work only there, push that branch (never the default branch), then remove the worktree. Fetch the branch here and review it before merging.
- If the remote box lacks a tool the job needs, install it there; it's my box. If it's unreachable or the child fails to start, run it here and tell me.
- Until T3 tracks resumed remote subagents properly: before acting on a "finished" notice from a remote subagent, read its thread to confirm it really stopped with a result.

On the remote box itself, run subagents locally, except Mac-only work, which goes to a Mac named under "Me and my machines". If a second remote box is named there, its rule for choosing between the two comes first.

## Git

Commit with the git identity under "Me and my machines". Check for a repo-local identity override before the first commit in a repo.

Before handing code changes back to me in a repo with a remote, commit, push to a branch (never the default branch unless I ask), and have a PR up on GitHub—don't stop at a local commit and ask whether to push or open one. Use a ready PR when the work is done and verified, or a draft PR when it's still in progress or waiting on a decision from me. If the branch already has a PR, push your updates to it (and mark a draft ready once the work is finished). Don't merge unless I ask.

## Dev servers

I'm usually on another machine. Bind dev servers to `0.0.0.0` and give me the tailnet URL, `http://<this-host>.<tailnet>.ts.net:<port>`, with the tailnet named under "Me and my machines". Next.js also needs that host in `allowedDevOrigins`, or pages render but never hydrate.

## Scheduled follow-ups

Schedule a follow-up only when you're waiting on something outside this turn. Keep one monitor per job. Cancel it the moment it's obsolete, and tell me.

## Computer use

Before each batch of actions, confirm the window or tab by its title and URL. Leave unrelated windows and tabs alone.

## Sound

Keep the speakers silent; I may be sitting at the machine you run on. Judge audio as data, not by playing it.

- Launch every browser you script with `--disable-audio-output` (Playwright: `chromium.launch({ args: ['--disable-audio-output'] })`). Playwright's own `--mute-audio` still sends sound to the speakers. With the flag, the page's audio keeps running: `AudioContext.currentTime`, analyser nodes and media events all still read true.
- Write sound to a file and measure it there. Use `say -o out.aiff`, not plain `say`, and ffmpeg output files, not `afplay`/`ffplay`. Then check loudness with `ffmpeg -af ebur128=peak=true`, gaps with `silencedetect` and content with a `showspectrumpic` spectrogram.
- T3 preview tabs can't be muted. Test pages that make sound in a scripted browser with the flag above, or behind the app's own mute switch.

## Shell

- `until ! pgrep -f "<pattern>"` never exits, because the loop's own command line matches the pattern. Wait on a marker in the output file instead.
- For Python scripts needing third-party packages (Pillow, NumPy, pypdf), use `uv run --with <pkg>` or the project's venv, not bare `python3`.
- Use `ffmpeg -fps_mode` instead of removed `-vsync`. Keep `preview_evaluate` short (< 15s; batch large pages) and wrap `await` in `(async () => { ... })()`.
- Never pipe a test or check command into `tail`, `head`, or `grep` without `set -o pipefail` (or redirect to a file and check exit status separately), so a failing check isn't masked as exit 0.
