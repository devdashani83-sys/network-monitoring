#!/bin/bash

echo "================================"
echo "   NETWORK MONITORING DEPLOYMENT"
echo "================================"

echo "Starting deployment..."

docker compose up -d --build

if [ $? -eq 0 ]
then
    echo "DEPLOYMENT SUCCESSFUL"
    docker compose ps
else
    echo "DEPLOYMENT FAILED"
    exit 1
fi
