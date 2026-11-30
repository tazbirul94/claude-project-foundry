---
name: eng-onboard
description: Inspect a repository and propose scoped project checks and profiles.
disable-model-invocation: true
---
Read `.claude/framework/policy.md`. Inspect Git state, manifests, versions, existing instructions, scripts and CI. Do not read credential files. Run doctor. Suggest only relevant profiles and exact existing build/test commands. Show the proposed config diff before executing new project commands. Do not install tools. Record missing dependencies, conflicting hooks and source revision. Output stack inventory, commands, approval needs and next action. Validate using existing project checks after configuration is reviewed.
