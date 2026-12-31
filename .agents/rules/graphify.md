---
trigger: always_on
description: Consult the project knowledge graph at graphify-out/ for codebase and architecture questions.
---

## graphify

This project has a graphify knowledge graph at graphify-out/.

Rules:
- For codebase, component hierarchy, UI/UX architecture, or Next.js route questions, always consult the local knowledge graph at `graphify-out/graph.json` first.
- To query: run `K:\AI\tools\ladi\scripts\ladi.cmd memory query "<question>"` (or `.\graphify.cmd query "<question>"`).
- Read `graphify-out/GRAPH_REPORT.md` for broad architectural summaries.
- After modifying code, components, or documentation files in an active session, run `.\graphify.cmd update .` from the project root to keep the local AST knowledge graph synchronized (AST-only, 0 token cost).
