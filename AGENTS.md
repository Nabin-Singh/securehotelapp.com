# Project Agent Rules — Ima PMS (`securehotelapp.com`)

This repository contains **two Django 3.2 projects** working together:
- `ImaHotel/` — Backend REST API (`db_ima_hotel` on MySQL, DRF + SimpleJWT + Allauth)
- `bookingEnginePms/` — Web PMS & Booking Engine frontend (Django templates, calls `ImaHotel` via `settings.APIURL`, uses SQLite for local Django session/auth/admin state)

---

## Knowledge Graph Rules (`graphify` & `codebase-memory`)

Both **Graphify** (`graphify-out/`) and **Codebase Memory MCP** (`K-Ima-PMS-securehotelapp.com`) are initialized for this project. Both output/index folders are gitignored and stay local.

### 1. Query Graph First (Before Reading Many Files)
- Before broad codebase exploration, architecture questions, or multi-file refactors:
  - Query **Codebase Memory MCP**: `get_architecture`, `search_graph`, `trace_path`, `get_code_snippet`, or `query_graph`.
  - Or query **Graphify**: `graphify query "<question>"`, `graphify path "<A>" "<B>"`, `graphify explain "<symbol>"`, or read `graphify-out/GRAPH_REPORT.md`.
- Always call `check_index_coverage` after finding candidate paths when making impact, absence, or dead-code claims.
- Use `search_code`/grep only for exact string literals or paths reported as partial/excluded/unindexed.

### 2. Mandatory Post-Change Refresh
After **any meaningful code change** (adding/editing/deleting Python files, models, views, serializers, URLs, settings, or Docker/infra configs), you MUST update both tools before completing the task:

1. **Update Graphify (incremental AST rebuild):**
   ```powershell
   graphify update .
   ```
   *(If files were deleted and Graphify blocks shrink, run `graphify update . --force`.)*
   *(To regenerate HTML visualization after structural changes, run `graphify export html`.)*

2. **Re-index Codebase Memory MCP (if not auto-refreshed):**
   Call MCP tool `index_repository` with:
   - `repo_path`: absolute path to this repository (e.g. `K:/Ima-PMS/securehotelapp.com`)
   - `mode`: `"fast"` (or `"full"` after major structural changes / branch switches)
   Then verify with `detect_changes` or `index_status` when checking change impact.

### 3. Keep Vendor Assets Ignored
- `.graphifyignore` excludes `bookingEnginePms/static/`, `ImaHotel/media/`, `__pycache__/`, `*.sqlite3`, and `graphify-out/`.
- Do **not** remove those exclusions unless explicitly requested — otherwise FontAwesome SVGs and vendored JS bloat the knowledge graph.
- Never commit `graphify-out/` or `.cbm/` / `.codebase-memory/` directories (enforced via `.gitignore`).
