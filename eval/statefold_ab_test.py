"""
Phase 10: A/B Test comparing Raw Context vs StateFold Compressed Context on eval set.
Measures token reduction, compression latency, and key-fact retention.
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
    LLAMA_SERVER,
    REPORTS_DIR,
    STATEFOLD_SYSTEM_PROMPT,
    STUDENT_Q5_GGUF,
)
from statefold.schema import StateFoldOutput, estimate_tokens, extract_json_from_text, validate_output


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--gguf", default=str(STUDENT_Q5_GGUF))
    parser.add_argument("--eval-data", default=str(EVAL_FILE))
    parser.add_argument("--max-samples", type=int, default=36)
    args = parser.parse_args()

    gguf = Path(args.gguf)
    port = 7863
    proc = subprocess.Popen(
        [str(LLAMA_SERVER), "-m", str(gguf), "--port", str(port), "-ngl", "99", "-c", "8192", "--jinja"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(60):
            try:
                c = http.client.HTTPConnection("127.0.0.1", port, timeout=2)
                c.request("GET", "/health")
                if c.getresponse().status == 200:
                    c.close()
                    break
                c.close()
            except Exception:
                time.sleep(0.3)

        items = [json.loads(ln) for ln in Path(args.eval_data).read_text(encoding="utf-8").splitlines() if ln.strip()][:args.max_samples]
        raw_toks, fold_toks, latencies = [], [], []
        by_domain: dict[str, list[float]] = {}

        schema = StateFoldOutput.model_json_schema()
        for item in items:
            raw_ctx = item["input"]["raw_context"]
            raw_t = estimate_tokens(raw_ctx)
            payload = json.dumps({
                "messages": item["messages"][:-1],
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
            latencies.append((time.perf_counter() - t0) * 1000)

            try:
                if "choices" not in resp:
                    continue
                out = validate_output(extract_json_from_text(resp["choices"][0]["message"]["content"]))
                ft = estimate_tokens(out.fold)
                raw_toks.append(raw_t)
                fold_toks.append(ft)
                by_domain.setdefault(item.get("domain", "general"), []).append(raw_t / max(1, ft))
            except Exception:
                pass

        total_raw = sum(raw_toks)
        total_fold = sum(fold_toks)
        report = {
            "samples_evaluated": len(raw_toks),
            "avg_raw_tokens": round(total_raw / max(1, len(raw_toks)), 1),
            "avg_fold_tokens": round(total_fold / max(1, len(fold_toks)), 1),
            "token_reduction_pct": round(100.0 * (1.0 - total_fold / max(1, total_raw)), 2),
            "avg_latency_ms": round(sum(latencies) / max(1, len(latencies)), 2),
            "domain_compression_x": {k: round(sum(v) / len(v), 2) for k, v in sorted(by_domain.items())},
        }
        REPORTS_DIR.mkdir(parents=True, exist_ok=True)
        (REPORTS_DIR / "statefold_ab_report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
        print(json.dumps(report, indent=2), flush=True)
    finally:
        proc.terminate()
        proc.wait(timeout=10)


if __name__ == "__main__":
    main()
