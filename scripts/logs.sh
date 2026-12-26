#!/bin/bash

echo "================================"
echo "   NETWORK MONITORING LOGS"
echo "================================"

echo "Showing web service logs..."

docker compose logs --tail=20 web

echo "================================"
echo "Showing database logs..."

docker compose logs --tail=20 database
