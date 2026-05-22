#!/bin/bash

echo "======================================"
echo " OMS ALERT TEST"
echo "======================================"

echo ""
echo "Trigger fake epidemic spike..."

curl http://localhost:8000/simulate

sleep 10

echo ""
echo "Checking Prometheus..."
curl http://localhost:9090

echo ""
echo "Checking Alertmanager..."
curl http://localhost:9093

echo ""
echo "Checking Grafana..."
curl http://localhost:3000

echo ""
echo "If configured correctly:"
echo "- Email sent"
echo "- Telegram sent"
echo "- SMS webhook triggered"
echo ""