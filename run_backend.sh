#!/bin/bash

# Backend Run Script
# Starts the FastAPI backend server

set -e

SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_ROOT="$SCRIPT_DIR"

echo "================================"
echo "🚀 Starting Support Agent Backend"
echo "================================"
echo ""

# Check if Ollama is running
echo "Checking Ollama connection..."
if ! timeout 2 python3 -c "import requests; requests.get('http://localhost:11434/api/tags', timeout=1)" 2>/dev/null; then
    echo "⚠ Ollama is not running on localhost:11434"
    echo ""
    echo "Please start Ollama in a new terminal:"
    echo "  ollama serve"
    echo ""
    echo "And download a model:"
    echo "  ollama pull llama2"
    exit 1
fi
echo "✓ Ollama is running"
echo ""

# Activate virtual environment
cd "$PROJECT_ROOT/backend"
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Run setup.sh first."
    exit 1
fi

source venv/bin/activate

# Check if .env exists
if [ ! -f ".env" ]; then
    echo "Creating .env file..."
    cp .env.example .env
fi

# Start the backend
echo "Starting FastAPI server..."
echo "Backend will be available at: http://localhost:8000"
echo ""

python -m uvicorn api.main:app --reload --host 0.0.0.0 --port 8000
