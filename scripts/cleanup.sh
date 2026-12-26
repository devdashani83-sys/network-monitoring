#!/bin/bash

echo "================================"
echo "   NETWORK MONITORING CLEANUP"
echo "================================"

echo "Removing stopped project containers..."

docker compose rm -f

echo "Cleanup completed!"

echo "Current Docker storage:"
docker system df
