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
