# Write and maintain your handbook

Markdown is the editable source. The generated handbook adds navigation, search, on-page links, copyable examples and a responsive reading layout.

## Build and preview
```sh
python3 .claude/framework/docs.py
python3 .claude/framework/docs.py --check
```
Open docs/site/index.html directly in a browser. No package install, web server, external font or CDN is needed. Edit README.md and application docs, then rebuild; do not edit generated HTML directly. Theme sources are .claude/framework/docs-assets/book.css and book.js.

## Write for a task
Start with purpose and a useful example. Use headings for navigation, tables for inputs/alternatives, and numbered lists for real sequences. Show required, conditional and optional inputs explicitly; do not imply placeholders were executed.

Use fenced code for exact copyable commands. GitHub-style Note/Tip/Important/Warning/ Caution blockquotes become callouts. Tables, inline code, headings, links/images and simple lists are supported. A strictly linear flowchart LR Mermaid sequence becomes a semantic workflow list; unsupported diagrams remain code. Raw HTML is escaped. This is a restricted Markdown renderer, not complete GitHub-flavored Markdown.

## Review before publication
Source content and linked attachments still need secret/data review. Known local/private paths and remote images are blocked, but this is not a content scanner or arbitrary SVG/security sanitizer. No hosting or publication occurs automatically. Browser clipboard behavior depends on permissions; failed automatic copy selects the text for manual copying. Generated-file ownership prevents accidental overwrite of unrelated edits; there is no concurrent-writer or crash-safe transaction guarantee.

## Keep evidence separate
A polished document does not establish passing tests, correct architecture or verified integrations. Record actual source/version/commands/results and keep unknowns visible. Rebuild docs after changing project records and review the resulting source/output diff.

## Optional localhost preview

```sh
python3 .claude/framework/serve_docs.py --port 8000
```

Open http://localhost:8000/docs/index.html for the handbook or http://localhost:8000/docs/skill-dashboard/index.html for Skill Lab (generate the dashboard first). The helper finds its project independently of the shell working directory. It binds to loopback and serves only generated handbook/dashboard files; it does not build, mutate or expose the whole project. Use --root PATH for another generated workspace and Ctrl+C to stop. If port 8000 is occupied, stop your old preview or choose --port 8001. A plain `python3 -m http.server --directory docs/site` depends on the shell directory and serves the handbook at /index.html instead.
