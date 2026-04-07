"""
LLM configuration and initialization for Ollama-based language models.
"""
from typing import Optional
from langchain_community.llms import Ollama
from backend.config.settings import (
    LLM_MODEL,
    LLM_BASE_URL,
    LLM_TEMPERATURE,
    LLM_MAX_TOKENS,
)
from backend.config.logger import logger

class LLMManager:
    """Manages LLM configuration and instances."""
    
    AVAILABLE_MODELS = {
        "llama2": "llama2",
        "mistral": "mistral",
        "mixtral": "mixtral",
        "phi": "neural-chat",
        "neural-chat": "neural-chat",
    }
    
    def __init__(self):
        """Initialize LLM manager."""
        self.model = LLM_MODEL
        self.base_url = LLM_BASE_URL
        self.temperature = LLM_TEMPERATURE
        self.max_tokens = LLM_MAX_TOKENS
        self.llm = None
    
    def initialize_ollama_model(self, model_name: Optional[str] = None) -> Ollama:
        """
        Initialize Ollama-based LLM.
        
        Args:
            model_name: Name of the model (defaults to LLM_MODEL)
            
        Returns:
            Initialized LLM instance
        """
        model = model_name or self.model
        
        # Map model name to actual model identifier
        actual_model = self.AVAILABLE_MODELS.get(model, model)
        
        logger.info(f"Initializing Ollama LLM: {actual_model}")
        logger.info(f"  - Base URL: {self.base_url}")
        logger.info(f"  - Temperature: {self.temperature}")
        logger.info(f"  - Max tokens: {self.max_tokens}")
        
        try:
            llm = Ollama(
                model=actual_model,
                base_url=self.base_url,
                temperature=self.temperature,
                num_predict=self.max_tokens,
            )
            
            # Test connection
            logger.info("Testing LLM connection...")
            response = llm.invoke("Hello")
            logger.info(f"✓ Ollama LLM initialized successfully")
            logger.info(f"  Response: {response[:100]}...")
            
            self.llm = llm
            return llm
        
        except Exception as e:
            logger.error(f"Failed to initialize Ollama LLM: {str(e)}")
            logger.warning("Make sure Ollama is running with: ollama serve")
            raise
    
    def get_llm(self) -> Ollama:
        """
        Get initialized LLM or initialize if not already done.
        
        Returns:
            LLM instance
        """
        if self.llm is None:
            self.initialize_ollama_model()
        
        return self.llm

# Global LLM manager instance
_llm_manager = None

def get_llm_manager() -> LLMManager:
    """Get or create LLM manager instance."""
    global _llm_manager
    
    if _llm_manager is None:
        _llm_manager = LLMManager()
    
    return _llm_manager

def get_llm() -> Ollama:
    """Get initialized LLM instance."""
    manager = get_llm_manager()
    return manager.get_llm()
