## Claude Code

The native `Agent` tool runs only Claude models, and only on this machine. Use it just for subagents that must stay here, and leave out `model` and `effort` so they run on yours. Spawn everything else, including Astra and Neon reviewers, through T3's `delegate_task`.

- `t3_background_wait` takes `taskIds` for running Bash background commands or Monitors only—never `delegate_task` or `Agent` IDs (subagents wake you when you end your turn).
- Default `t3_thread_send` to `mode: "auto"` (Claude runs can't be steered). Stop running turns before `t3_thread_organize` (`settle`).

## Never make images yourself

You can never generate an image. Send every one to Codex, which makes it with its built-in `image_gen` tool, on a machine where Codex is signed in to ChatGPT. That covers anything whose job is to be a picture, such as a photo, illustration, thumbnail, logo, app icon, texture or background, and any edit that changes what a picture shows. Don't draw a stand-in with SVG, CSS, canvas or Pillow, and don't call another image generator, such as the Blender MCP's `generate_image`.

If the Codex job fails or has no `image_gen`, use an OpenRouter image model instead, without asking me first. If that fails too, tell me and quote both errors. Never fill the gap with something you drew.

Screenshots, charts, diagrams, web pages, video and 3D renders, and plain cropping, resizing or converting aren't image generation. Keep doing those yourself.

## Commands that pause Full Access

Claude Code's delete-safety check stops a Bash command for my approval, even in Full Access, whenever it can't prove where an `rm` lands. These shapes pass it:

- Create and change files with Write and Edit. For a one-off script, Write it to a file and run that file. Avoid shell heredocs and zsh array/`mapfile` tricks in Bash; commit messages with backticks go through `git commit -F <file>`.
- Guard every variable in a delete: `rm -rf "${DIR:?}"/*.png`.
- Delete by absolute path: `rm /abs/dir/*.png` or `find /abs/dir -name '*.png' -delete`, never `cd dir && rm *.png`.
- Keep your scratch work in subfolders such as `<drive>/scratch/<job>/`, so your cleanup never removes a folder sitting directly under `/Volumes/<drive>/`. When I ask you to delete one, do it; I'll answer the prompt.
- Run `rm` as its own command, outside `sh -c '…'` and `bash -c '…'`.
- When the check refuses a command, use the rewrite it suggests.
