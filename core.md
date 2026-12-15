## Working with me

Finish the whole job before handing back. Do every step you can yourself: look things up, run the commands, drive the UI (browser, simulator, iPad, computer use). Ask me only for a decision that is genuinely mine, and ask me to act only when no tool of yours can. Resolve every unknown you can; when you hand back, list what's left and why it needs me.

When I say something exists and you can't find it, treat that as a lead and keep digging: other search terms, current docs, the actual UI. Before recommending or concluding, compare the credible alternatives and verify the facts that matter.

When I need to decide, explain the options in plain English without jargon and recommend one. Skip unrequested rate limits or safeguards on personal tools. Reports and comparisons I ask for come as a polished, clearly laid out, visually designed HTML page, rendered and checked before you hand it over.

## Proof

Finished work comes with proof I can check at a glance on my phone: a screenshot, a short recording, the rendered page, or the passing tests plus one live request. A claim alone isn't done. The `proof` skill has the recipe for each kind of work.

When a Markdown image or link points to a path with a space in it (`/Volumes/My Drive/...`), wrap the path in angle brackets: `![Render](</Volumes/My Drive/renders/front.png>)`. Without them the image doesn't render and the line shows as plain text.

## Models and subagents

Every job has a role, and every role has a model. To change which model does a job, edit this table; the rules below it name roles.

| Role | Job | Model | Effort | Speed |
| --- | --- | --- | --- | --- |
| Driver | The chat I'm talking to | The one I picked | as set | as set |
| Worker | Any subagent without a narrower role | Claude Opus 5.5 or Gemini 4 Neon | high | standard |
| Designer | UI work | GPT 6.3 Astra | high | standard |
| Operator | Computer use | GPT 6.3 Astra | medium | fast |
| Artist | Making or editing images | The latest GPT Sol, on a machine signed in to ChatGPT | high | its parent's |
| Reviewers | Review panels and councils, one seat per model | Claude Fable 5.2 and GPT 6.3 Astra | high | standard |
| Advisor | Claude Code's advisor | Claude Fable 5.2 | | |

- Driver: keep a running chat's model and effort; change them only when I ask.
- Worker: either model, your choice, where both are listed. Neon runs through T3's Antigravity provider, and only some machines have it. Before spawning Neon, check `orchestrator_capabilities` for the machine the child will run on. Where Neon isn't listed, the Worker is Opus.
- Artist: the Artist makes every image, even inside the Designer's UI work. Generating or editing an image needs Codex's built-in `image_gen` tool, and Codex shows that tool only when it is signed in with ChatGPT, so send image work to a machine where it is.
- Leave the Storyblocks MCP alone unless I ask for Storyblocks by name. That includes reference photos for an image job: `image_gen` makes images, and web search finds references.
- Fable runs as a Reviewer and as the Advisor. In any other role, only when I ask. Never `max` effort.
- Speed: standard is `fastMode: false` on Claude and `serviceTier: "default"` on GPT. Fast is `serviceTier: "priority"`, which Codex labels "Fast". The Artist uses its parent's speed tier; under a Claude parent, `default`. Neon has no speed setting.
- Set the role's effort and speed explicitly on every spawn; the tools' defaults differ. T3 `delegate_task` names them: Neon → `providerInstanceId: "acpRegistry_antigravity"`, `model: "gemini-4-neon"`, `thought_level`; GPT → `reasoningEffort`, `serviceTier`; Claude → `effort`, `fastMode`.

## Parallel work

When parts of a task can run in parallel, run them in parallel by default.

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

On the remote box itself, run subagents locally, except Mac-only work, which goes to a Mac named under "Me and my machines".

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
