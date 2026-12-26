#!/bin/bash

show_header() {
    echo "================================"
    echo "   NETWORK MONITORING HEALTH"
    echo "================================"
}

check_containers() {
    if docker compose ps --status running -q | grep -q .
    then
        echo "SUCCESS: Docker containers are running."
        docker compose ps
    else
        echo "WARNING: No Docker containers are running."
    fi
}

show_header
check_containers
