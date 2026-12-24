# BS CADO Cloud Lab: Cloud Is the Platform

Launch your first cloud server, publish it, secure it, ship it in containers, and automate it with AI. A welcome lab for **BS CADO Semester I**, DIT - FEST - Hamdard University, with an optional mini-cloud demo.

> **Cost & Security Reminder:** Never use the AWS Root user for daily lab work. Enable MFA and AWS Budgets/billing alerts before launching EC2 instances or running monitoring stacks.

## Author
**Iqbal Uddin Khan**, Assistant Professor and BS/AD Program Coordinator, Department of IT, Hamdard University Karachi

- LinkedIn: https://www.linkedin.com/in/iqbaluddinkhan/
- GitHub: https://github.com/iqbalsound

## Start here
- **Account Setup (First-Time Students):** [AWS Free Tier Setup & Security Guide](docs/AWS_FREE_TIER_GUIDE_BS_CADO.md) (root vs. IAM, AWS Console, signup steps, and billing alerts)
- **Students:** [Lab Guide](docs/LAB_GUIDE.md)
- **Presenter:** [slides](slides/) and [project report](REPORT.md)

## Mini-cloud quick start (optional)
```powershell
git clone git@github.com:iqbalsound/cado-cloud-workshop.git C:\cado-cloud-lab
cd C:\cado-cloud-lab
docker compose up -d --build --scale api=3
```

## Repository layout
| Path | Content |
|---|---|
| `docs/` | Lab guide, AWS Free Tier setup guide, and AI prompt |
| `slides/` | Deck V5 |
| `scripts/` | Lab scripts |
| `docker-compose.yml`, `api/`, `nginx/`, `prometheus/`, `grafana/`, `data/`, `tools/` | Mini-cloud demo |
| `archive/` | Earlier deck, guide and commands |

## Source code

### `scripts/deploy.sh`

```bash
#!/usr/bin/env bash
# deploy.sh - one-command web server setup for Ubuntu Server
set -euo pipefail
 
NAME="${1:-Student}"
 
echo "Updating the package list..."
sudo apt-get update -y
 
echo "Installing nginx and ufw..."
sudo apt-get install -y nginx ufw
 
echo "Configuring the firewall (SSH first!)..."
sudo ufw allow OpenSSH
sudo ufw allow 'Nginx HTTP'
sudo ufw --force enable
 
echo "Writing the web page..."
sudo tee /var/www/html/index.html > /dev/null <<HTML
<!DOCTYPE html>
<html>
<head><title>My Cloud Server</title></head>
<body style="font-family:Arial;text-align:center;margin-top:80px">
<h1>Deployed by a script!</h1>
<p>${NAME} | BS CADO, Semester I</p>
</body>
</html>
HTML
 
echo "Starting nginx..."
sudo systemctl enable --now nginx
 
echo "Done. Open the page in your browser."
```

### `scripts/aws-webserver.sh`

```bash
#!/bin/bash
# aws-webserver.sh - EC2 user data: one script, one web server.
# EC2 runs user data as root at first boot: no sudo needed.
set -eu
export DEBIAN_FRONTEND=noninteractive
 
STUDENT_NAME="YOUR NAME"
 
apt-get update -y
apt-get install -y nginx
 
# Ask the EC2 metadata service (IMDSv2) about this server.
TOKEN=$(curl -sf --max-time 3 -X PUT \
  "http://169.254.169.254/latest/api/token" \
  -H "X-aws-ec2-metadata-token-ttl-seconds: 60" || true)
meta() {
  curl -sf --max-time 3 \
    -H "X-aws-ec2-metadata-token: ${TOKEN}" \
    "http://169.254.169.254/latest/meta-data/$1" || echo "unknown"
}
INSTANCE_ID=$(meta instance-id)
ZONE=$(meta placement/availability-zone)
TYPE=$(meta instance-type)
 
cat > /var/www/html/index.html << HTML
<!DOCTYPE html>
<html>
<head><title>My Server on Amazon</title></head>
<body style="font-family:Arial;text-align:center;margin-top:60px">
<h1>Hello from Amazon!</h1>
<p>Built by ${STUDENT_NAME} | BS CADO, Semester I</p>
<p>Server ID: ${INSTANCE_ID}</p>
<p>Zone: ${ZONE} | Type: ${TYPE}</p>
<p>This server was built by one script. No clicks.</p>
</body>
</html>
HTML
 
systemctl enable --now nginx
echo "aws-webserver.sh finished"
```

### `scripts/containers.sh`

```bash
#!/usr/bin/env bash
# Lab Task 4: run on the Ubuntu server, after Docker is installed
set -euo pipefail

mkdir -p ~/site
echo '<h1>Hello from a container!</h1>' > ~/site/index.html
sudo ufw allow 8081/tcp

for i in 1 2 3; do
  docker run -d --name web$i --restart unless-stopped \
    -p 808$i:80 -v ~/site:/usr/share/nginx/html:ro \
    nginx:stable-alpine
done

for p in 8081 8082 8083; do curl -s --retry 5 --retry-connrefused --retry-delay 1 localhost:$p; done
docker ps
```

### `scripts/inspect-vm.sh`

```bash
#!/usr/bin/env bash
# From the deck: identify the OS, CPU and virtualization of your Linux VM
uname -r
cat /etc/os-release
lscpu
systemd-detect-virt
```

### `docs/AI_PROMPT.txt`

```text
Write a Bash script for Ubuntu Server LTS that:
1. installs nginx and ufw,
2. allows OpenSSH and Nginx HTTP in the firewall,
3. enables the firewall without prompting,
4. writes an HTML page that shows YOUR NAME and
   BS CADO Semester I,
5. enables and starts nginx.
Use set -euo pipefail and put a comment on every
line. Do not delete any files.
```

### `docker-compose.yml`

```yaml
name: cado-cloud-lab

services:
  api:
    build: ./api
    image: cado/finance-api:1.0
    restart: unless-stopped
    environment:
      DATA_FILE: /data/transactions.csv
    volumes:
      - ./data:/data:ro
    expose:
      - "8000"

  lb:
    image: nginx:stable-alpine
    restart: unless-stopped
    ports:
      - "8080:80"
    volumes:
      - ./nginx/default.conf:/etc/nginx/conf.d/default.conf:ro
    depends_on:
      - api

  storage:
    image: chrislusf/seaweedfs:latest
    command: server -s3 -dir=/data -ip.bind=0.0.0.0
    restart: unless-stopped
    environment:
      AWS_ACCESS_KEY_ID: cadoadmin
      AWS_SECRET_ACCESS_KEY: cadosecret123
    ports:
      - "8333:8333"
    volumes:
      - storage-data:/data

  prometheus:
    image: prom/prometheus:latest
    restart: unless-stopped
    ports:
      - "9090:9090"
    volumes:
      - ./prometheus/prometheus.yml:/etc/prometheus/prometheus.yml:ro

  grafana:
    image: grafana/grafana:latest
    restart: unless-stopped
    ports:
      - "3000:3000"
    environment:
      GF_AUTH_ANONYMOUS_ENABLED: "true"
      GF_AUTH_ANONYMOUS_ORG_ROLE: Admin
      GF_DASHBOARDS_DEFAULT_HOME_DASHBOARD_PATH: /var/lib/grafana/dashboards/cloud.json
    volumes:
      - ./grafana/provisioning:/etc/grafana/provisioning:ro
      - ./grafana/dashboards:/var/lib/grafana/dashboards:ro
    depends_on:
      - prometheus

volumes:
  storage-data:
```

### `api/Dockerfile`

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY app.py .
ENV PYTHONUNBUFFERED=1
EXPOSE 8000
USER nobody
CMD ["python", "app.py"]
```

### `api/app.py`

```python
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
```

### `nginx/default.conf`

```nginx
server {
    listen 80;
    resolver 127.0.0.11 valid=2s ipv6=off;

    location / {
        set $backend http://api:8000;
        proxy_pass $backend;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
    }
}
```

### `prometheus/prometheus.yml`

```yaml
global:
  scrape_interval: 5s

scrape_configs:
  - job_name: api
    dns_sd_configs:
      - names: ["api"]
        type: A
        port: 8000
        refresh_interval: 5s
```

### `grafana/provisioning/datasources/prometheus.yml`

```yaml
apiVersion: 1
datasources:
  - name: Prometheus
    uid: prom
    type: prometheus
    access: proxy
    url: http://prometheus:9090
    isDefault: true
```

### `grafana/provisioning/dashboards/dashboards.yml`

```yaml
apiVersion: 1
providers:
  - name: cado
    type: file
    options:
      path: /var/lib/grafana/dashboards
```

### `grafana/dashboards/cloud.json`

```json
{
  "uid": "cado-cloud",
  "title": "CADO Cloud Lab - Live",
  "schemaVersion": 39,
  "version": 1,
  "refresh": "5s",
  "time": {
    "from": "now-5m",
    "to": "now"
  },
  "panels": [
    {
      "id": 1,
      "type": "stat",
      "title": "Running replicas",
      "datasource": {
        "type": "prometheus",
        "uid": "prom"
      },
      "gridPos": {
        "x": 0,
        "y": 0,
        "w": 6,
        "h": 5
      },
      "targets": [
        {
          "refId": "A",
          "expr": "count(up{job=\"api\"} == 1)",
          "datasource": {
            "type": "prometheus",
            "uid": "prom"
          }
        }
      ],
      "options": {
        "colorMode": "background",
        "graphMode": "none",
        "reduceOptions": {
          "calcs": [
            "lastNotNull"
          ]
        }
      },
      "fieldConfig": {
        "defaults": {
          "decimals": 0
        },
        "overrides": []
      }
    },
    {
      "id": 2,
      "type": "stat",
      "title": "Requests per second (all)",
      "datasource": {
        "type": "prometheus",
        "uid": "prom"
      },
      "gridPos": {
        "x": 6,
        "y": 0,
        "w": 6,
        "h": 5
      },
      "targets": [
        {
          "refId": "A",
          "expr": "sum(rate(http_requests_total{path=\"/summary\"}[30s]))",
          "datasource": {
            "type": "prometheus",
            "uid": "prom"
          }
        }
      ],
      "options": {
        "colorMode": "background",
        "graphMode": "none",
        "reduceOptions": {
          "calcs": [
            "lastNotNull"
          ]
        }
      },
      "fieldConfig": {
        "defaults": {
          "decimals": 0
        },
        "overrides": []
      }
    },
    {
      "id": 3,
      "type": "stat",
      "title": "Average response time (ms)",
      "datasource": {
        "type": "prometheus",
        "uid": "prom"
      },
      "gridPos": {
        "x": 12,
        "y": 0,
        "w": 6,
        "h": 5
      },
      "targets": [
        {
          "refId": "A",
          "expr": "1000 * sum(rate(http_request_seconds_sum[30s])) / sum(rate(http_request_seconds_count[30s]))",
          "datasource": {
            "type": "prometheus",
            "uid": "prom"
          }
        }
      ],
      "options": {
        "colorMode": "background",
        "graphMode": "none",
        "reduceOptions": {
          "calcs": [
            "lastNotNull"
          ]
        }
      },
      "fieldConfig": {
        "defaults": {
          "decimals": 0
        },
        "overrides": []
      }
    },
    {
      "id": 4,
      "type": "stat",
      "title": "Total requests served",
      "datasource": {
        "type": "prometheus",
        "uid": "prom"
      },
      "gridPos": {
        "x": 18,
        "y": 0,
        "w": 6,
        "h": 5
      },
      "targets": [
        {
          "refId": "A",
          "expr": "sum(http_requests_total)",
          "datasource": {
            "type": "prometheus",
            "uid": "prom"
          }
        }
      ],
      "options": {
        "colorMode": "background",
        "graphMode": "none",
        "reduceOptions": {
          "calcs": [
            "lastNotNull"
          ]
        }
      },
      "fieldConfig": {
        "defaults": {
          "decimals": 0
        },
        "overrides": []
      }
    },
    {
      "id": 5,
      "type": "timeseries",
      "title": "Requests per second, one line per replica",
      "datasource": {
        "type": "prometheus",
        "uid": "prom"
      },
      "gridPos": {
        "x": 0,
        "y": 5,
        "w": 12,
        "h": 9
      },
      "targets": [
        {
          "refId": "A",
          "expr": "sum by (instance) (rate(http_requests_total{path=\"/summary\"}[30s]))",
          "legendFormat": "{{instance}}",
          "datasource": {
            "type": "prometheus",
            "uid": "prom"
          }
        }
      ],
      "fieldConfig": {
        "defaults": {
          "unit": "reqps",
          "custom": {
            "lineWidth": 2,
            "fillOpacity": 15
          }
        },
        "overrides": []
      }
    },
    {
      "id": 6,
      "type": "timeseries",
      "title": "Average response time (ms)",
      "datasource": {
        "type": "prometheus",
        "uid": "prom"
      },
      "gridPos": {
        "x": 12,
        "y": 5,
        "w": 12,
        "h": 9
      },
      "targets": [
        {
          "refId": "A",
          "expr": "1000 * sum(rate(http_request_seconds_sum[30s])) / sum(rate(http_request_seconds_count[30s]))",
          "legendFormat": "response time",
          "datasource": {
            "type": "prometheus",
            "uid": "prom"
          }
        }
      ],
      "fieldConfig": {
        "defaults": {
          "unit": "ms",
          "custom": {
            "lineWidth": 2,
            "fillOpacity": 15
          }
        },
        "overrides": []
      }
    }
  ]
}
```

### `tools/storage_demo.py`

```python
"""Cloud object storage demo (S3 API). Needs: pip install boto3
Usage: python storage_demo.py          (full demo)
       python storage_demo.py --list   (list what is stored)"""
import sys
import boto3
from botocore.config import Config

BUCKET = "cado-finance-data"
s3 = boto3.client(
    "s3", endpoint_url="http://localhost:8333",
    aws_access_key_id="cadoadmin",
    aws_secret_access_key="cadosecret123",
    region_name="us-east-1",
    config=Config(signature_version="s3v4",
                  s3={"addressing_style": "path"}))


def show():
    print("\nObjects in", BUCKET)
    r = s3.list_object_versions(Bucket=BUCKET)
    for v in r.get("Versions", []):
        flag = "LATEST" if v["IsLatest"] else "older "
        print(f"  {flag} {v['Key']}  ({v['Size']} bytes)")


def main():
    if "--list" in sys.argv:
        return show()
    print("1. Creating bucket and turning on versioning")
    try:
        s3.create_bucket(Bucket=BUCKET)
    except Exception as e:
        print("   (bucket exists or:", type(e).__name__ + ")")
    s3.put_bucket_versioning(
        Bucket=BUCKET, VersioningConfiguration={"Status": "Enabled"})

    tags = "classification=internal&owner=finance&retention=7y"
    print("2. Uploading financial files with a naming standard")
    files = {
        "data/trial_balance_Q3.csv": "finance/2026/Q3/trial_balance.csv",
        "data/expense_report_Sep.csv": "finance/2026/09/expenses.csv",
        "data/transactions.csv": "finance/2026/Q3/transactions.csv",
    }
    for src, key in files.items():
        s3.upload_file(src, BUCKET, key)
        s3.put_object_tagging(Bucket=BUCKET, Key=key, Tagging={
            "TagSet": [{"Key": k, "Value": v} for k, v in
                       (t.split("=") for t in tags.split("&"))]})
        print("   uploaded", key)

    print("3. A correction arrives: upload a new version of one file")
    body = open("data/trial_balance_Q3.csv").read()
    body = body.replace("Utilities Expense,Expense,250000",
                        "Utilities Expense,Expense,260000")
    s3.put_object(Bucket=BUCKET, Key=files["data/trial_balance_Q3.csv"],
                  Body=body.encode())
    show()

    print("\n4. Tags on the trial balance (governance metadata)")
    t = s3.get_object_tagging(
        Bucket=BUCKET, Key="finance/2026/Q3/trial_balance.csv")
    for x in t["TagSet"]:
        print("  ", x["Key"], "=", x["Value"])

    print("\n5. Time-limited share link (valid 5 minutes)")
    print(s3.generate_presigned_url(
        "get_object", ExpiresIn=300,
        Params={"Bucket": BUCKET,
                "Key": "finance/2026/09/expenses.csv"}))

    print("\n6. Lifecycle rule (optional feature)")
    try:
        s3.put_bucket_lifecycle_configuration(
            Bucket=BUCKET, LifecycleConfiguration={"Rules": [{
                "ID": "expire-old-versions", "Status": "Enabled",
                "Filter": {"Prefix": "finance/"},
                "NoncurrentVersionExpiration": {"NoncurrentDays": 365}}]})
        print("   rule saved: old versions expire after 365 days")
    except Exception as e:
        print("   not supported by this build:", type(e).__name__)


main()
```

### `tools/loadgen.py`

```python
"""Simple load generator. Usage: python loadgen.py URL SECONDS THREADS
Example: python loadgen.py http://localhost:8080/summary 40 24"""
import sys, threading, time, urllib.request

url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:8080/summary"
secs = int(sys.argv[2]) if len(sys.argv) > 2 else 40
threads = int(sys.argv[3]) if len(sys.argv) > 3 else 24
done = [0, 0]                       # ok, errors
lock = threading.Lock()
stop = time.time() + secs


def worker():
    while time.time() < stop:
        try:
            urllib.request.urlopen(url, timeout=10).read()
            with lock:
                done[0] += 1
        except Exception:
            with lock:
                done[1] += 1


for _ in range(threads):
    threading.Thread(target=worker, daemon=True).start()
last = 0
while time.time() < stop:
    time.sleep(5)
    print(f"{int(stop - time.time()):>3}s left | ok={done[0]} "
          f"errors={done[1]} | {(done[0] - last) // 5} req/s")
    last = done[0]
print("finished:", done[0], "requests,", done[1], "errors")
```

### `tools/make_data.py`

```python
"""Create the synthetic financial files for the CADO cloud lab.
No personal data. Run: python tools/make_data.py"""
import csv, random
from datetime import datetime, timedelta

random.seed(2611)
BRANCHES = ["KHI-Clifton", "KHI-Saddar", "KHI-Gulshan", "KHI-Korangi",
            "KHI-Nazimabad", "KHI-DHA", "KHI-Landhi", "KHI-Malir",
            "KHI-Tariq-Road", "KHI-Port-Qasim"]
TYPES = ["PAYMENT", "TRANSFER", "DEPOSIT", "WITHDRAWAL"]
CHANNELS = ["BRANCH", "MOBILE", "WEB", "ATM"]
start = datetime(2026, 7, 1, 8, 0, 0)

with open("data/transactions.csv", "w", newline="") as f:
    w = csv.writer(f)
    w.writerow(["txn_id", "txn_datetime", "branch", "txn_type",
                "amount_pkr", "channel"])
    rows = []
    for _ in range(20000):
        d = start + timedelta(days=random.randint(0, 91),
                              hours=random.randint(0, 11),
                              minutes=random.randint(0, 59))
        amt = min(int(random.lognormvariate(10.3, 0.9)), 900000)
        rows.append((d, random.choice(BRANCHES), random.choice(TYPES),
                     amt, random.choice(CHANNELS)))
    rows.sort()
    for i, (d, b, t, a, c) in enumerate(rows, 1):
        w.writerow([f"TX{i:06d}", d.strftime("%Y-%m-%d %H:%M:%S"),
                    b, t, a, c])

open("data/trial_balance_Q3.csv", "w").write("""account,type,debit_pkr,credit_pkr
Cash at Bank,Asset,4200000,0
Accounts Receivable,Asset,2850000,0
Inventory,Asset,1950000,0
Equipment,Asset,3400000,0
Prepaid Expenses,Asset,300000,0
Accounts Payable,Liability,0,2100000
Bank Loan,Liability,0,3000000
Share Capital,Equity,0,5000000
Retained Earnings,Equity,0,1550000
Sales Revenue,Income,0,6800000
Cost of Sales,Expense,3600000,0
Salaries Expense,Expense,1500000,0
Rent Expense,Expense,400000,0
Utilities Expense,Expense,250000,0
TOTAL,,18450000,18450000
""")

open("data/expense_report_Sep.csv", "w").write("""department,category,amount_pkr
Operations,Cloud hosting,540000
Operations,Internet and telecom,180000
Engineering,Software licences,320000
Engineering,Training,150000
Finance,Audit fees,210000
Marketing,Advertising,460000
HR,Recruitment,175000
Admin,Office supplies,90000
""")
print("data files created")
```

### `archive/deck-demo-commands.sh`

```bash
# Commands shown on the slides. Reference only: run one at a time.
# Needs Tauri/Electron apps, Podman, a k3d cluster with a cado-api
# deployment and traces_sample.jsonl, none of which are in this repo.

# Demo 1: process and memory check
ps -eo pid,comm,rss,vsz,nlwp --sort=-rss | grep -E "tauri|cado-desktop|electron" | head -n 6

# Demo 2: rootless Podman
podman info --format '{{.Host.Security.Rootless}} {{.Host.RemoteSocket.Exists}}'
podman run --rm --name cado-web -d -p 8080:80 docker.io/library/nginx:alpine
podman inspect --format '{{.Name}} | Pid={{.State.Pid}}' cado-web

# Demo 3: k3d
kubectl get nodes -o wide
kubectl scale deployment cado-api --replicas=4
POD=$(kubectl get pods -l app=cado-api -o jsonpath='{.items[0].metadata.name}')
kubectl delete pod "$POD" --wait=false && kubectl get pods -l app=cado-api -w

# Demo 4: traces
grep -E "trace_id|http.status_code|duration_ms|level=ERROR" traces_sample.jsonl
```

### `.gitignore`

```text
# Word documents
*.[dD][oO][cC][xX]
~$*

# Secrets and keys
*.pem
*.key
.env
id_ed25519*

# Local files
.venv/
__pycache__/
*.pyc
*.zip
.DS_Store
Thumbs.db
```

### `.gitattributes`

```text
*.sh text eol=lf
*.yml text eol=lf
*.conf text eol=lf
Dockerfile text eol=lf
*.pptx binary
```

Lab commands for each task are in the [Lab Guide](docs/LAB_GUIDE.md).
