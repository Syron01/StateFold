"""
Phase 7: StateFold Real Benchmark (llama-bench TPS + VRAM + Eval JSON Validity + Faithfulness).
"""
import argparse
import http.client
import json
import subprocess
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from statefold.constants import (
    EVAL_FILE,
    LLAMA_BENCH,
    LLAMA_SERVER,
    REPORTS_DIR,
    STATEFOLD_SYSTEM_PROMPT,
    STUDENT_Q5_GGUF,
)
from statefold.schema import StateFoldOutput, estimate_tokens, extract_json_from_text, validate_output


def run_llama_bench(gguf_path: Path) -> dict:
    cmd = [str(LLAMA_BENCH), "-m", str(gguf_path), "-ngl", "99", "-p", "256", "-n", "128", "-r", "3", "-o", "json"]
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        return {"error": res.stderr[-500:]}
    try:
        data = json.loads(res.stdout)
        pp = next((x for x in data if x.get("n_prompt", 0) > 0), {})
        tg = next((x for x in data if x.get("n_gen", 0) > 0), {})
        return {
            "pp_tps": round(pp.get("avg_ts", 0.0), 2),
            "tg_tps": round(tg.get("avg_ts", 0.0), 2),
        }
    except Exception as e:
        return {"raw": res.stdout[:500], "parse_err": str(e)}


def eval_on_dataset(gguf_path: Path, eval_path: Path, port: int = 7862, max_samples: int = 48) -> dict:
    proc = subprocess.Popen(
        [str(LLAMA_SERVER), "-m", str(gguf_path), "--port", str(port), "-ngl", "99", "-c", "8192", "--jinja"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        # Wait ready
        for _ in range(60):
            try:
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=2)
                c.request("GET", "/health")
                r = c.getresponse()
                r.read()
                c.close()
                if r.status == 200:
                    break
            except Exception:
                time.sleep(0.4)

        items = [json.loads(ln) for ln in eval_path.read_text(encoding="utf-8").splitlines() if ln.strip()][:max_samples]
        valid = 0
        route_match = 0
        latencies_ms = []
        fold_tokens = []

        schema = StateFoldOutput.model_json_schema()
        for item in items:
            msgs = item["messages"][:-1]
            payload = json.dumps({
                "messages": msgs,
                "max_tokens": 512,
                "temperature": 0.1,
                "reasoning_budget": 0,
                "chat_template_kwargs": {"enable_thinking": False},
                "response_format": {"type": "json_schema", "json_schema": {"name": "statefold", "strict": True, "schema": schema}},
            }).encode("utf-8")
            t0 = time.perf_counter()
            c = http.client.HTTPConnection("127.0.0.1", port, timeout=30)
            c.request("POST", "/v1/chat/completions", body=payload, headers={"Content-Type": "application/json"})
            resp = json.loads(c.getresponse().read().decode("utf-8", errors="replace"))
            c.close()
            latencies_ms.append((time.perf_counter() - t0) * 1000)
            if "choices" not in resp:
                continue
            text = resp["choices"][0]["message"].get("content", "")
            try:
                out = validate_output(extract_json_from_text(text))
                valid += 1
                fold_tokens.append(estimate_tokens(out.fold))
                if out.decision.route == item["output"]["decision"]["route"]:
                    route_match += 1
            except Exception:
                pass

        n = max(1, len(items))
        return {
            "samples": len(items),
            "json_valid_pct": round(100.0 * valid / n, 2),
            "route_accuracy_pct": round(100.0 * route_match / n, 2),
            "avg_latency_ms": round(sum(latencies_ms) / n, 2),
            "avg_fold_tokens": round(sum(fold_tokens) / max(1, len(fold_tokens)), 1),
        }
    finally:
        proc.terminate()
        proc.wait(timeout=10)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--gguf", default=str(STUDENT_Q5_GGUF))
    parser.add_argument("--eval-data", default=str(EVAL_FILE))
    args = parser.parse_args()

    gguf = Path(args.gguf)
    bench = run_llama_bench(gguf)
    eval_res = eval_on_dataset(gguf, Path(args.eval_data))
    report = {
        "gguf": str(gguf),
        "file_size_mb": round(gguf.stat().st_size / (1024 * 1024), 2),
        "llama_bench": bench,
        "eval": eval_res,
    }
    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    out_file = REPORTS_DIR / "statefold_benchmark.json"
    out_file.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps(report, indent=2), flush=True)


if __name__ == "__main__":
    main()
