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
