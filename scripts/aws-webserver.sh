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
