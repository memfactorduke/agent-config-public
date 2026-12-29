## Claude Code

The native `Agent` tool runs only Claude models, and only on this machine. Use it just for subagents that must stay here, and leave out `model` and `effort` so they run on yours. Spawn everything else, including Astra and Neon reviewers, through T3's `delegate_task`.

- `t3_background_wait` takes `taskIds` for running Bash background commands or Monitors only—never `delegate_task` or `Agent` IDs (subagents wake you when you end your turn).
- Default `t3_thread_send` to `mode: "auto"` (Claude runs can't be steered). Stop running turns before `t3_thread_organize` (`settle`).

## Commands that pause Full Access

Claude Code's delete-safety check stops a Bash command for my approval, even in Full Access, whenever it can't prove where an `rm` lands. These shapes pass it:

- Create and change files with Write and Edit. For a one-off script, Write it to a file and run that file. Avoid shell heredocs and zsh array/`mapfile` tricks in Bash; commit messages with backticks go through `git commit -F <file>`.
- Guard every variable in a delete: `rm -rf "${DIR:?}"/*.png`.
- Delete by absolute path: `rm /abs/dir/*.png` or `find /abs/dir -name '*.png' -delete`, never `cd dir && rm *.png`.
- Keep your scratch work in subfolders such as `<drive>/scratch/<job>/`, so your cleanup never removes a folder sitting directly under `/Volumes/<drive>/`. When I ask you to delete one, do it; I'll answer the prompt.
- Run `rm` as its own command, outside `sh -c '…'` and `bash -c '…'`.
- When the check refuses a command, use the rewrite it suggests.
