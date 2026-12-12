# pstack model configuration. One line per role. Delete a line to fall back to the skill default.
# `inherit-parent` or `auto` as a value: the role runs on the parent chat model (omit Task `model`). Alias entries in a panel list still count toward its fan-out.
# Managed by agent-config. Coding lines run GPT 6.2 Sol. Panel lines name the Reviewers from the role table under "Models and subagents" in the global instructions. Always high effort.
# defaults: 3
# budget: medium (high)
feature, refactoring: gpt-6.2-sol high
bug-fix: gpt-6.2-sol high
perf-issue: gpt-6.2-sol high
hillclimb: gpt-6.2-sol high
judgment and prose: gpt-6.2-sol high
arena runners: gpt-6.3-astra high, fable high
arena cross-judge pool: fable high, gpt-6.3-astra high
swarm workers: gpt-6.2-sol high
interrogate reviewers: gpt-6.3-astra high, fable high
