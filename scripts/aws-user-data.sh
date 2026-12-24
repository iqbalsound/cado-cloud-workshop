#!/bin/bash
apt update
apt install -y nginx
echo "<h1>Built automatically</h1>" > /var/www/html/index.html
