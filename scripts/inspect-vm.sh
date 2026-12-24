#!/usr/bin/env bash
# From the deck: identify the OS, CPU and virtualization of your Linux VM
uname -r
cat /etc/os-release
lscpu
systemd-detect-virt
