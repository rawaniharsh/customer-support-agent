#!/bin/bash

# Frontend Run Script
# Starts the React development server

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_ROOT="$SCRIPT_DIR"

echo "================================"
echo "🚀 Starting Support Agent Frontend"
echo "================================"
echo ""

cd "$PROJECT_ROOT/frontend"

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo "Dependencies not found. Installing..."
    npm install
fi

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
fi

# Start the frontend
echo "Starting React development server..."
echo "Frontend will be available at: http://localhost:3000"
echo ""

npm start
