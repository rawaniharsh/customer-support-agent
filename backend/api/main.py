"""
FastAPI backend for the autonomous customer support agent.
"""
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List, Dict
from contextlib import asynccontextmanager
import asyncio
from datetime import datetime

from backend.config.settings import (
    API_HOST,
    API_PORT,
    API_DEBUG,
    CORS_ORIGINS,
    CONFIDENCE_THRESHOLD,
)
from backend.config.logger import logger
from backend.config.llm import get_llm
from backend.rag.ingestion import get_rag_retriever
from backend.agents.workflow import get_support_workflow
from backend.tools.actions import execute_tool, AVAILABLE_TOOLS

# Request/Response models
class ChatMessage(BaseModel):
    """Chat message model."""
    role: str  # "user" or "assistant"
    content: str

class ChatRequest(BaseModel):
    """Chat request model."""
    message: str
    conversation_id: Optional[str] = None
    include_context: bool = False

class ChatResponse(BaseModel):
    """Chat response model."""
    response: str
    intent: str
    confidence: float
    escalated: bool
    ticket_id: Optional[str] = None
    metadata: Dict

class TicketRequest(BaseModel):
    """Support ticket creation request."""
    title: str
    description: str
    priority: str = "medium"  # low, medium, high, urgent
    customer_name: str
    customer_email: str

class TicketResponse(BaseModel):
    """Support ticket response."""
    success: bool
    ticket_id: str
    message: str

class HealthResponse(BaseModel):
    """Health check response."""
    status: str
    timestamp: str
    models_loaded: Dict[str, bool]

# Global state
llm = None
rag_retriever = None
workflow = None
models_loaded = {"llm": False, "embeddings": False, "workflow": False}

# Lifespan context manager for startup/shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):
    """Manage app startup and shutdown."""
    global llm, rag_retriever, workflow, models_loaded
    
    logger.info("=" * 70)
    logger.info("🚀 Starting Support Agent Backend")
    logger.info("=" * 70)
    
    try:
        # Load LLM
        logger.info("\n[1/3] Loading Language Model...")
        llm = get_llm()
        models_loaded["llm"] = True
        logger.info("✓ LLM loaded successfully\n")
        
        # Load RAG retriever
        logger.info("[2/3] Loading RAG Retriever and Vector Store...")
        rag_retriever = get_rag_retriever()
        models_loaded["embeddings"] = True
        logger.info("✓ RAG retriever initialized\n")
        
        # Initialize workflow
        logger.info("[3/3] Initializing Support Agent Workflow...")
        import backend.tools.actions as tools_module
        workflow = get_support_workflow(
            llm,
            rag_retriever,
            tools_module,
            confidence_threshold=CONFIDENCE_THRESHOLD
        )
        models_loaded["workflow"] = True
        logger.info("✓ Workflow initialized\n")
        
        logger.info("=" * 70)
        logger.info("✅ Backend startup completed successfully!")
        logger.info("=" * 70 + "\n")
    
    except Exception as e:
        logger.error(f"❌ Startup error: {str(e)}")
        logger.error("Please ensure Ollama is running: ollama serve")
        raise
    
    # Yield control to the app
    yield
    
    # Shutdown
    logger.info("\n" + "=" * 70)
    logger.info("🛑 Shutting down Support Agent Backend")
    logger.info("=" * 70)

# Create FastAPI app
app = FastAPI(
    title="Autonomous Customer Support Agent",
    description="Production-ready support agent using LangGraph, LangChain, and Open-Source LLMs",
    version="1.0.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Routes

@app.get("/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint.
    
    Returns:
        Health status and model information
    """
    status = "healthy" if all(models_loaded.values()) else "degraded"
    
    return HealthResponse(
        status=status,
        timestamp=datetime.now().isoformat(),
        models_loaded=models_loaded
    )

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Process user message and return AI response.
    
    Args:
        request: Chat request with user message
        
    Returns:
        AI response with metadata
    """
    if not all(models_loaded.values()):
        raise HTTPException(
            status_code=503,
            detail="Models not loaded. Please check the server logs."
        )
    
    try:
        logger.info(f"Chat request received: {request.message[:100]}...")
        
        # Process query through workflow
        result = workflow.process_query(request.message)
        
        response = ChatResponse(
            response=result["response"],
            intent=result["intent"],
            confidence=result["confidence"],
            escalated=result["escalated"],
            ticket_id=result.get("ticket_id"),
            metadata=result.get("metadata", {})
        )
        
        logger.info(f"Chat response sent (escalated: {response.escalated})")
        return response
    
    except Exception as e:
        logger.error(f"Chat processing error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error processing chat: {str(e)}"
        )

@app.post("/create-ticket", response_model=TicketResponse)
async def create_ticket(request: TicketRequest):
    """
    Create a support ticket.
    
    Args:
        request: Ticket creation request
        
    Returns:
        Created ticket information
    """
    try:
        logger.info(f"Ticket creation request: {request.title}")
        
        result = execute_tool(
            "create_ticket",
            title=request.title,
            description=request.description,
            priority=request.priority,
            customer_name=request.customer_name,
            customer_email=request.customer_email
        )
        
        if result.get("success"):
            return TicketResponse(
                success=True,
                ticket_id=result["ticket_id"],
                message=result["message"]
            )
        else:
            raise HTTPException(
                status_code=400,
                detail=result.get("error", "Failed to create ticket")
            )
    
    except Exception as e:
        logger.error(f"Ticket creation error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error creating ticket: {str(e)}"
        )

@app.get("/tickets/{ticket_id}")
async def get_ticket(ticket_id: str):
    """
    Retrieve ticket information.
    
    Args:
        ticket_id: Ticket ID
        
    Returns:
        Ticket details
    """
    try:
        result = execute_tool("get_ticket", ticket_id=ticket_id)
        
        if result.get("success"):
            return result["ticket"]
        else:
            raise HTTPException(
                status_code=404,
                detail=result.get("error", "Ticket not found")
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving ticket: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving ticket: {str(e)}"
        )

@app.get("/orders/{order_id}")
async def get_order(order_id: str):
    """
    Retrieve order information.
    
    Args:
        order_id: Order ID
        
    Returns:
        Order details
    """
    try:
        result = execute_tool("get_order", order_id=order_id)
        
        if result.get("success"):
            return result["order"]
        else:
            raise HTTPException(
                status_code=404,
                detail=result.get("error", "Order not found")
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error retrieving order: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving order: {str(e)}"
        )

@app.get("/orders/{order_id}/track")
async def track_order(order_id: str):
    """
    Get order tracking information.
    
    Args:
        order_id: Order ID
        
    Returns:
        Tracking information
    """
    try:
        result = execute_tool("track_order", order_id=order_id)
        
        if result.get("success"):
            return result["tracking"]
        else:
            raise HTTPException(
                status_code=404,
                detail=result.get("error", "Tracking not found")
            )
    
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error tracking order: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Error tracking order: {str(e)}"
        )

@app.get("/tools")
async def list_available_tools():
    """
    List all available tools.
    
    Returns:
        List of tool names and descriptions
    """
    tools_info = {
        "available_tools": list(AVAILABLE_TOOLS.keys()),
        "total_tools": len(AVAILABLE_TOOLS)
    }
    return tools_info

@app.get("/")
async def root():
    """Root endpoint with API information."""
    return {
        "name": "Autonomous Customer Support Agent",
        "version": "1.0.0",
        "description": "Production-ready support agent using LangGraph, LangChain, and Open-Source LLMs",
        "endpoints": {
            "health": "/health",
            "chat": "/chat (POST)",
            "create_ticket": "/create-ticket (POST)",
            "get_ticket": "/tickets/{ticket_id}",
            "get_order": "/orders/{order_id}",
            "track_order": "/orders/{order_id}/track",
            "tools": "/tools",
        }
    }

# Error handlers
@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {str(exc)}")
    return {
        "error": "Internal server error",
        "detail": str(exc) if API_DEBUG else "An error occurred"
    }

if __name__ == "__main__":
    import uvicorn
    
    logger.info(f"Starting server on {API_HOST}:{API_PORT}")
    uvicorn.run(
        app,
        host=API_HOST,
        port=API_PORT,
        debug=API_DEBUG,
        log_level="info"
    )
