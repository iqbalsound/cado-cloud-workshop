"""CADO Finance API - a tiny cloud service with zero dependencies.
Endpoints: /  /health  /summary  /metrics"""
import csv, json, os, socket, time
from collections import defaultdict
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Lock

DATA = os.environ.get("DATA_FILE", "/data/transactions.csv")
VERSION = os.environ.get("APP_VERSION", "1.0")
HOST = socket.gethostname()
START = time.time()
LOCK = Lock()
HITS = defaultdict(int)
SECS = [0.0, 0]          # total seconds, request count


def summary():
    t0 = time.time()
    total, rows = 0, 0
    by_type = defaultdict(lambda: [0, 0])
    by_branch = defaultdict(int)
    with open(DATA, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            amt = int(r["amount_pkr"])
            rows += 1
            total += amt
            by_type[r["txn_type"]][0] += 1
            by_type[r["txn_type"]][1] += amt
            by_branch[r["branch"]] += amt
    top = sorted(by_branch.items(), key=lambda x: -x[1])[:5]
    return {
        "rows": rows,
        "total_pkr": total,
        "by_type": {k: {"count": v[0], "total_pkr": v[1]}
                    for k, v in by_type.items()},
        "top_branches": [{"branch": b, "total_pkr": a} for b, a in top],
        "compute_ms": round((time.time() - t0) * 1000, 1),
    }


def metrics():
    lines = ["# TYPE http_requests_total counter"]
    with LOCK:
        for path, n in HITS.items():
            lines.append(f'http_requests_total{{path="{path}"}} {n}')
        lines += ["# TYPE http_request_seconds summary",
                  f"http_request_seconds_sum {SECS[0]}",
                  f"http_request_seconds_count {SECS[1]}"]
    lines += ["# TYPE app_uptime_seconds gauge",
              f"app_uptime_seconds {int(time.time() - START)}"]
    return "\n".join(lines) + "\n"


class Handler(BaseHTTPRequestHandler):
    def reply(self, code, body, ctype="application/json"):
        data = body.encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("X-Served-By", HOST)
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        t0 = time.time()
        path = self.path.split("?")[0]
        if path == "/metrics":
            return self.reply(200, metrics(), "text/plain")
        if path == "/":
            body = {"service": "cado-finance-api", "version": VERSION,
                    "served_by": HOST,
                    "try": ["/health", "/summary", "/metrics"]}
        elif path == "/health":
            body = {"status": "ok", "served_by": HOST}
        elif path == "/summary":
            body = summary()
            body["served_by"] = HOST
        else:
            return self.reply(404, json.dumps({"error": "not found"}))
        self.reply(200, json.dumps(body, indent=2))
        with LOCK:
            HITS[path] += 1
            SECS[0] += time.time() - t0
            SECS[1] += 1


if __name__ == "__main__":
    print(f"cado-finance-api {VERSION} on {HOST}:8000", flush=True)
    ThreadingHTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
