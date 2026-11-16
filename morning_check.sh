#!/bin/bash
# My first automated DevOps morning check script

echo "=== Starting Morning Kitchen Check ==="
mkdir -p daily_logs
echo "Report generated on: $(date)" > daily_logs/report.txt
echo "Current user: $(whoami)" >> daily_logs/report.txt
echo "=== Check Complete! Report saved in daily_logs/report.txt ==="
