#!/bin/bash

# Support Agent Setup Script
# Sets up the complete environment for both backend and frontend

set -e

echo "================================"
echo "🚀 Support Agent Setup"
echo "================================"
echo ""

# Get project root
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_ROOT="$SCRIPT_DIR"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Python version
echo -e "${YELLOW}[1/6] Checking Python installation...${NC}"
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Python3 is not installed. Please install Python 3.9 or higher.${NC}"
    exit 1
fi
PYTHON_VERSION=$(python3 --version | awk '{print $2}')
echo -e "${GREEN}✓ Python $PYTHON_VERSION found${NC}"
echo ""

# Check if Node.js is installed
echo -e "${YELLOW}[2/6] Checking Node.js installation...${NC}"
if ! command -v node &> /dev/null; then
    echo -e "${YELLOW}⚠ Node.js is not installed. Frontend setup will be skipped.${NC}"
    SKIP_FRONTEND=true
else
    NODE_VERSION=$(node --version)
    echo -e "${GREEN}✓ Node.js $NODE_VERSION found${NC}"
    SKIP_FRONTEND=false
fi
echo ""

# Setup backend
echo -e "${YELLOW}[3/6] Setting up backend environment...${NC}"
cd "$PROJECT_ROOT/backend"

# Create virtual environment if it doesn't exist
if [ ! -d "venv" ]; then
    echo "Creating Python virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
source venv/bin/activate
echo -e "${GREEN}✓ Virtual environment activated${NC}"
echo ""

# Copy .env file if it doesn't exist
if [ ! -f ".env" ]; then
    cp .env.example .env
    echo -e "${GREEN}✓ Created .env file (using defaults)${NC}"
else
    echo -e "${GREEN}✓ .env file already exists${NC}"
fi
echo ""

# Install backend dependencies
echo -e "${YELLOW}[4/6] Installing backend dependencies...${NC}"
pip install --upgrade pip setuptools wheel -q
pip install -r requirements.txt -q
echo -e "${GREEN}✓ Backend dependencies installed${NC}"
echo ""

# Setup frontend
if [ "$SKIP_FRONTEND" = false ]; then
    echo -e "${YELLOW}[5/6] Setting up frontend environment...${NC}"
    cd "$PROJECT_ROOT/frontend"
    
    # Copy .env file if it doesn't exist
    if [ ! -f ".env" ]; then
        cp .env.example .env
        echo -e "${GREEN}✓ Created frontend .env file${NC}"
    fi
    
    # Install frontend dependencies
    echo "Installing frontend dependencies..."
    npm install -q
    echo -e "${GREEN}✓ Frontend dependencies installed${NC}"
else
    echo -e "${YELLOW}[5/6] Skipping frontend setup (Node.js not found)${NC}"
fi
echo ""

# Check Ollama
echo -e "${YELLOW}[6/6] Checking Ollama installation...${NC}"
if ! command -v ollama &> /dev/null; then
    echo -e "${YELLOW}⚠ Ollama is not installed${NC}"
    echo "To install Ollama, visit: https://ollama.ai"
    echo "After installation, download a model:"
    echo "  ollama pull llama2"
    echo "  ollama pull mistral"
    echo "  ollama pull mixtral"
else
    OLLAMA_VERSION=$(ollama --version 2>/dev/null || echo "unknown")
    echo -e "${GREEN}✓ Ollama is installed${NC}"
fi
echo ""

echo -e "${GREEN}================================${NC}"
echo -e "${GREEN}✅ Setup completed successfully!${NC}"
echo -e "${GREEN}================================${NC}"
echo ""

echo -e "${YELLOW}Next steps:${NC}"
echo ""
echo "1. Start Ollama (in a new terminal):"
echo "   ollama serve"
echo ""
echo "2. Download an LLM model (in another new terminal):"
echo "   ollama pull llama2"
echo ""
echo "3. Start the backend:"
echo "   cd backend"
echo "   source venv/bin/activate"
echo "   python -m uvicorn api.main:app --reload"
echo ""
if [ "$SKIP_FRONTEND" = false ]; then
    echo "4. Start the frontend (in another new terminal):"
    echo "   cd frontend"
    echo "   npm start"
    echo ""
    echo "5. Open your browser to http://localhost:3000"
fi
echo ""
echo "For more information, see README.md"
