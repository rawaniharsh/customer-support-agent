#!/bin/bash

# Final setup verification and quick start guide
# This script provides a summary of the deployment

echo ""
echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║                                                                    ║"
echo "║     🤖 AUTONOMOUS CUSTOMER SUPPORT AGENT - QUICK START GUIDE     ║"
echo "║                                                                    ║"
echo "║     Production-Ready Multi-Agent System using:                   ║"
echo "║     • LangGraph (Orchestration)                                  ║"
echo "║     • LangChain (LLM Framework)                                  ║"
echo "║     • Ollama (Local LLMs)                                        ║"
echo "║     • Chroma (Vector Database)                                   ║"
echo "║                                                                    ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""

# Detect OS
OS_TYPE=$(uname -s)
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

echo "📊 Project Information"
echo "─────────────────────────────────────"
echo "Location: $(pwd)"
echo "OS: $OS_TYPE"
echo "Python: $(python3 --version 2>/dev/null || echo 'Not found')"
echo "Node.js: $(node --version 2>/dev/null || echo 'Not found')"
echo "Docker: $(docker --version 2>/dev/null || echo 'Not found')"
echo ""

echo "📁 Directory Structure"
echo "─────────────────────────────────────"
echo "✓ backend/          - FastAPI backend"
echo "✓ frontend/         - React UI"
echo "✓ company_docs/     - Knowledge base (7 PDFs)"
echo "✓ README.md         - Main documentation"
echo "✓ ARCHITECTURE.md   - System design"
echo "✓ DEPLOYMENT.md     - Deployment guide"
echo ""

echo "🚀 Quick Start (3 Steps)"
echo "─────────────────────────────────────"
echo ""
echo "Step 1: Setup Project (once)"
echo "   $ chmod +x setup.sh"
echo "   $ ./setup.sh"
echo ""
echo "Step 2: Start Services (4 terminals)"
echo "   Terminal 1: ollama serve"
echo "   Terminal 2: ollama pull llama2"
echo "   Terminal 3: ./run_backend.sh"
echo "   Terminal 4: ./run_frontend.sh"
echo ""
echo "Step 3: Open Browser"
echo "   → http://localhost:3000"
echo ""

echo "🔗 Important URLs"
echo "─────────────────────────────────────"
echo "Frontend:        http://localhost:3000"
echo "Backend API:     http://localhost:8000"
echo "API Docs:        http://localhost:8000/docs"
echo "Health Check:    http://localhost:8000/health"
echo "Ollama:          http://localhost:11434"
echo ""

echo "📝 Example Queries to Try"
echo "─────────────────────────────────────"
echo "✓ 'What is your refund policy?'"
echo "✓ 'I want to return my order'"
echo "✓ 'How much does shipping cost?'"
echo "✓ 'My app keeps crashing'"
echo "✓ 'How do I reset my password?'"
echo "✓ 'Can I speak to someone?'"
echo ""

echo "🛠️ Configuration Files"
echo "─────────────────────────────────────"
if [ -f "backend/.env" ]; then
    echo "✓ backend/.env exists"
else
    echo "⚠ backend/.env not found (copy from .env.example)"
fi

if [ -f "frontend/.env" ]; then
    echo "✓ frontend/.env exists"
else
    echo "⚠ frontend/.env not found (copy from .env.example)"
fi
echo ""

echo "📚 Documentation"
echo "─────────────────────────────────────"
echo "README.md        - Overview & quick start"
echo "ARCHITECTURE.md  - System design & internals"
echo "DEPLOYMENT.md    - Production deployment"
echo "PROJECT_SUMMARY.md - Complete project details"
echo ""

echo "🚀 Deployment Options"
echo "─────────────────────────────────────"
echo "Local:           ./setup.sh && ./run_backend.sh"
echo "Docker:          docker-compose up"
echo "Kubernetes:      kubectl apply -f *.yaml"
echo "AWS:             See DEPLOYMENT.md"
echo "GCP:             See DEPLOYMENT.md"
echo "Azure:           See DEPLOYMENT.md"
echo ""

echo "🧪 Testing"
echo "─────────────────────────────────────"
echo "Run tests:       python test_backend.py"
echo "Tests:           6 comprehensive test cases"
echo ""

echo "🎯 System Architecture"
echo "─────────────────────────────────────"
echo "User Query"
echo "    ↓"
echo "[Intent Classifier]"
echo "    ↓"
echo "[Knowledge Retrieval] ← RAG"
echo "    ↓"
echo "[Response Generator] ← LLM"
echo "    ↓"
echo "[Action Agent]"
echo "    ↓"
echo "[Confidence Evaluator]"
echo "    ↓"
echo "├─ High Confidence? → Return Response"
echo "└─ Low Confidence?  → Escalate to Human"
echo ""

echo "📊 Project Statistics"
echo "─────────────────────────────────────"
echo "Files:           50+"
echo "Lines of Code:   8000+"
echo "Agents:          6 specialized"
echo "API Endpoints:   8 endpoints"
echo "PDF Documents:   7 knowledge base"
echo "Technologies:    10+ frameworks"
echo ""

echo "✅ Verification Checklist"
echo "─────────────────────────────────────"

# Check Python
if command -v python3 &> /dev/null; then
    echo "✓ Python installed"
else
    echo "✗ Python not found - Install Python 3.9+"
fi

# Check Node (optional)
if command -v node &> /dev/null; then
    echo "✓ Node.js installed"
else
    echo "⚠ Node.js not found (optional - frontend setup will be skipped)"
fi

# Check Docker (optional)
if command -v docker &> /dev/null; then
    echo "✓ Docker installed"
else
    echo "⚠ Docker not found (optional - use for containerization)"
fi

# Check Ollama (important)
if command -v ollama &> /dev/null; then
    echo "✓ Ollama installed"
else
    echo "✗ Ollama not found - REQUIRED for LLM"
    echo "  Install from: https://ollama.ai"
fi

# Check PDF files
pdf_count=$(find company_docs -name "*.pdf" -type f 2>/dev/null | wc -l)
if [ "$pdf_count" -eq 7 ]; then
    echo "✓ Knowledge base complete ($pdf_count PDFs)"
else
    echo "⚠ Knowledge base incomplete ($pdf_count/7 PDFs)"
fi

echo ""

echo "🎓 Next Steps"
echo "─────────────────────────────────────"
echo "1. Read README.md for overview"
echo "2. Run ./setup.sh to initialize"
echo "3. Start Ollama: ollama serve"
echo "4. Download model: ollama pull llama2"
echo "5. Run backend: ./run_backend.sh"
echo "6. Run frontend: ./run_frontend.sh"
echo "7. Open http://localhost:3000"
echo "8. Start chatting with the agent!"
echo ""

echo "💡 Pro Tips"
echo "─────────────────────────────────────"
echo "• Use faster model for CPU: ollama pull mistral"
echo "• Add your company docs to company_docs/"
echo "• Adjust confidence threshold in .env"
echo "• Monitor logs in backend/logs/"
echo "• Test with: python test_backend.py"
echo ""

echo "🤝 Support"
echo "─────────────────────────────────────"
echo "Documentation:   Check README.md"
echo "Architecture:    Read ARCHITECTURE.md"
echo "Deployment:      See DEPLOYMENT.md"
echo "Issues:          Check DEPLOYMENT.md troubleshooting"
echo ""

echo "╔════════════════════════════════════════════════════════════════════╗"
echo "║  Ready to build intelligent customer support? Get started now! 🚀 ║"
echo "╚════════════════════════════════════════════════════════════════════╝"
echo ""
