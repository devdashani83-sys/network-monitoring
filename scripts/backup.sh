#!/bin/bash

echo "================================"
echo "   NETWORK MONITORING BACKUP"
echo "================================"

BACKUP_DIR="backups"
TIMESTAMP=$(date +"%Y-%m-%d_%H-%M-%S")

mkdir -p "$BACKUP_DIR"

echo "Starting MongoDB backup..."

if docker compose exec -T database mongodump --archive > "$BACKUP_DIR/mongodb_$TIMESTAMP.archive"
then
    echo "BACKUP SUCCESSFUL"
    echo "Backup saved in $BACKUP_DIR"
else
    echo "BACKUP FAILED"
    rm -f "$BACKUP_DIR/mongodb_$TIMESTAMP.archive"
    exit 1
fi
