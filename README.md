```
          _________
         |  raw    |
         |  text   |
         |_________|
              |
              v
          _________
         |  fold   |
         |_________|
              |
              v
          _________
         |  state  |
         |_________|
```

# StateFold

StateFold is a local AI engine that compresses large raw text streams (10K-100K+ rows, up to ~2M chars) into compact, chronologically ordered context for a small local language model. It runs fully on your machine: a llama.cpp backend plus a FastAPI server on port 7870.

## What it does

- **Pre-Fold distillation** (`statefold/prefold.py`): strips telemetry noise, duplicate rows, and boilerplate while preserving query-relevant entities, numbers, dates, and contradiction/update markers.
- **Local inference**: serves a quantized GGUF model (`dripforge-turboX-q3km`) through llama.cpp with OpenAI-compatible endpoints.
- **Session engine**: multi-turn sessions with an explicit state ledger. Each turn applies ADD/DROP state operations and emits a strict JSON contract (`state`, `fold`, `decision`).
- **Routing**: a decision layer routes requests to `local_action` (tool calls) or `big_llm` (external model).
- **Persistence**: SQLite WAL database (`data/statefold.db`) records jobs, metrics, and the ADD/DROP ledger.
- **Autonomous ledger**: an in-memory "Delaware LLC" treasury tracking revenue, spend, and hired/fired human hands.
- **MCP tool** and **bilingual** TR/EN output matching the query language.

## Requirements

- Python 3.10+
- `llama-server.exe` and `dripforge-turboX-q3km.gguf` under `runtime/bin` and `runtime/models`
- A GPU with enough VRAM for the model (~700 MB in `low` mode, ~1.5 GB in `fast` mode)

## Install and run

```bash
pip install -r requirements.txt
python run.py --vram low --port 7870
```

Or use `start.bat` / `baslat.bat`, which start the server and open `http://127.0.0.1:7870`.

VRAM modes: `low` (default, ~700 MB), `zero` (pure CPU, 0 MB), `fast` (~2 GB). Other flags: `--host`, `--port`. Env vars: `STATEFOLD_HOST`, `STATEFOLD_PORT`, `STATEFOLD_VRAM_MODE`, `STATEFOLD_CTX_SIZE`, `STATEFOLD_THREADS`.

## Usage

Key endpoints on `http://127.0.0.1:7870`:

- `POST /v1/statefold` - single-pass fold + decision (JSON)
- `POST /v1/statefold/stream` - SSE streaming variant
- `POST /v1/sessions`, `GET/DELETE /v1/sessions/{id}` - session management
- `GET /` - architecture and roadmap page
- `GET /v1/memory/export` - export the full ledger

Example body for `/v1/statefold`:

```json
{
  "raw_context": "...large raw log or dataset...",
  "query": "what changed in pricing this week?",
  "domain": "finance",
  "tools": [],
  "current_state": [],
  "session_id": "new"
}
```

The response includes the distilled `fold`, the model `decision` (route, tool, args, confidence), token counts, compression ratio, and latency.

## Limitations

- Requires the specific GGUF model and llama.cpp binary in `runtime/`; they are not fetched automatically.
- The `big_llm` route expects an external OpenAI-compatible backend; without one, only `local_action` and `abort` are usable.
- The autonomous ledger is a demo/eval harness, not a real accounting system.

## License

No LICENSE file is included in the repository.
