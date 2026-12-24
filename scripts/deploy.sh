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
