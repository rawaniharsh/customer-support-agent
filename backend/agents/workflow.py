"""
LangGraph workflow orchestrating multi-agent support system with state management.
"""
from typing import Dict, List, Any
from dataclasses import dataclass, field
from datetime import datetime
from langgraph.graph import StateGraph, END
from backend.config.logger import logger

@dataclass
class AgentState:
    """State object passed between graph nodes."""
    user_query: str
    intent: str = ""
    intent_confidence: float = 0.0
    retrieved_context: str = ""
    retrieved_documents: List[Dict] = field(default_factory=list)
    generated_response: str = ""
    response_confidence: float = 0.0
    action_performed: str = ""
    action_result: Dict = field(default_factory=dict)
    should_escalate: bool = False
    escalation_reason: str = ""
    ticket_id: str = ""
    conversation_history: List[Dict] = field(default_factory=list)
    metadata: Dict = field(default_factory=dict)

class IntentClassificationAgent:
    """Classifies user query into support categories."""
    
    INTENT_CATEGORIES = {
        "billing": ["bill", "charge", "payment", "invoice", "cost", "refund", "price"],
        "refund_request": ["refund", "return", "money back", "reimbursement"],
        "technical_issue": ["error", "bug", "crash", "not working", "doesn't work", "technical", "issue", "problem", "broken"],
        "account_issue": ["account", "login", "password", "access", "register", "username", "email"],
        "general_inquiry": ["how", "what", "when", "where", "why", "help", "information", "product", "feature", "order", "shipping"],
        "escalation": ["speak to", "manager", "supervisor", "human", "representative", "escalate"]
    }
    
    @staticmethod
    def classify(state: AgentState, llm) -> AgentState:
        """
        Classify user intent.
        
        Args:
            state: Current agent state
            llm: Language model instance
            
        Returns:
            Updated state with intent
        """
        query = state.user_query.lower()
        
        # Rule-based classification
        for intent, keywords in IntentClassificationAgent.INTENT_CATEGORIES.items():
            if any(keyword in query for keyword in keywords):
                state.intent = intent
                state.intent_confidence = 0.9
                logger.info(f"✓ Intent classified: {intent} (confidence: {state.intent_confidence})")
                return state
        
        # Default intent
        state.intent = "general_inquiry"
        state.intent_confidence = 0.5
        logger.info(f"✓ Intent classified (default): {state.intent}")
        return state

class KnowledgeRetrievalAgent:
    """Retrieves relevant documents from vector database."""
    
    @staticmethod
    def retrieve(state: AgentState, rag_retriever) -> AgentState:
        """
        Retrieve relevant documents.
        
        Args:
            state: Current agent state
            rag_retriever: RAG retriever instance
            
        Returns:
            Updated state with retrieved context
        """
        try:
            retrieval_result = rag_retriever.retrieve(state.user_query)
            
            state.retrieved_context = retrieval_result["context"]
            state.retrieved_documents = retrieval_result["documents"]
            
            logger.info(f"✓ Retrieved {retrieval_result['num_documents']} relevant documents")
            return state
        except Exception as e:
            logger.error(f"Knowledge retrieval failed: {str(e)}")
            state.retrieved_context = ""
            state.retrieved_documents = []
            return state

class ResponseGenerationAgent:
    """Generates customer support response using retrieved context."""
    
    @staticmethod
    def generate(state: AgentState, llm) -> AgentState:
        """
        Generate response using LLM and retrieved context.
        
        Args:
            state: Current agent state
            llm: Language model instance
            
        Returns:
            Updated state with generated response
        """
        try:
            # Build context-aware prompt
            context_section = ""
            if state.retrieved_context:
                context_section = f"""
Based on our knowledge base:

{state.retrieved_context}

"""
            
            system_prompt = """You are a professional and empathetic customer support agent. 
Your goal is to:
1. Answer customer questions accurately and helpfully
2. Use the provided knowledge base context when available
3. Be concise but thorough
4. Offer clear next steps or solutions
5. If you cannot fully answer, suggest escalation to a human agent

Always maintain a professional and friendly tone."""
            
            prompt = f"""{system_prompt}

Customer Query: {state.user_query}

Intent: {state.intent}

{context_section}

Please provide a helpful response:"""
            
            # Call LLM
            response = llm.invoke(prompt)
            state.generated_response = response.content if hasattr(response, 'content') else str(response)
            
            logger.info(f"✓ Response generated (length: {len(state.generated_response)} chars)")
            return state
        except Exception as e:
            logger.error(f"Response generation failed: {str(e)}")
            state.generated_response = "I apologize, but I encountered an error processing your request. Please try again or contact our support team."
            return state

class ActionAgent:
    """Performs actions based on intent and context."""
    
    @staticmethod
    def act(state: AgentState, tools) -> AgentState:
        """
        Perform actions like ticket creation or order lookup.
        
        Args:
            state: Current agent state
            tools: Available tools
            
        Returns:
            Updated state with action results
        """
        action_performed = ""
        action_result = {}
        
        # Determine action based on intent
        if state.intent == "refund_request":
            action_performed = "create_ticket"
            action_result = tools.execute_tool(
                "create_ticket",
                title="Refund Request",
                description=state.user_query,
                customer_name="Customer",
                customer_email="customer@example.com",
                priority="high"
            )
            if action_result.get("success"):
                state.ticket_id = action_result.get("ticket_id", "")
                logger.info(f"✓ Action performed: {action_performed} (ticket_id: {state.ticket_id})")
        
        elif state.intent == "technical_issue":
            action_performed = "create_ticket"
            action_result = tools.execute_tool(
                "create_ticket",
                title="Technical Support",
                description=state.user_query,
                customer_name="Customer",
                customer_email="customer@example.com",
                priority="high"
            )
            if action_result.get("success"):
                state.ticket_id = action_result.get("ticket_id", "")
                logger.info(f"✓ Action performed: {action_performed} (ticket_id: {state.ticket_id})")
        
        elif "order" in state.user_query.lower():
            # Try to extract order ID and track
            action_performed = "track_order"
            action_result = tools.execute_tool("track_order", order_id="ORD-123456")
            logger.info(f"✓ Action performed: {action_performed}")
        
        state.action_performed = action_performed
        state.action_result = action_result
        
        return state

class ConfidenceEvaluationAgent:
    """Evaluates confidence of the generated response."""
    
    @staticmethod
    def evaluate(state: AgentState, threshold: float = 0.6) -> AgentState:
        """
        Evaluate response confidence.
        
        Args:
            state: Current agent state
            threshold: Confidence threshold for escalation
            
        Returns:
            Updated state with confidence score
        """
        # Calculate confidence based on multiple factors
        confidence = 0.5  # Base confidence
        
        # Factor 1: Intent confidence
        confidence += state.intent_confidence * 0.2
        
        # Factor 2: Retrieved documents
        if state.retrieved_documents:
            confidence += min(len(state.retrieved_documents) * 0.15, 0.3)
        
        # Factor 3: Response length and completeness
        if len(state.generated_response) > 100:
            confidence += 0.1
        
        # Factor 4: Specific keywords in response
        if any(phrase in state.generated_response.lower() for phrase in 
               ["based on", "according to", "we recommend", "our policy", "typically"]):
            confidence += 0.1
        
        state.response_confidence = min(confidence, 1.0)
        
        # Determine if escalation is needed
        if state.response_confidence < threshold:
            state.should_escalate = True
            state.escalation_reason = f"Low confidence score: {state.response_confidence:.2f}"
            logger.warning(f"⚠ Low confidence detected: {state.response_confidence:.2f}")
        
        logger.info(f"✓ Confidence evaluated: {state.response_confidence:.2f} (threshold: {threshold})")
        return state

class EscalationAgent:
    """Handles escalation to human support queue."""
    
    @staticmethod
    def escalate(state: AgentState, tools) -> AgentState:
        """
        Create escalation ticket.
        
        Args:
            state: Current agent state
            tools: Available tools
            
        Returns:
            Updated state with escalation ticket
        """
        if not state.should_escalate:
            return state
        
        # Create escalation ticket
        escalation_result = tools.execute_tool(
            "create_ticket",
            title=f"Escalation Required - {state.intent.replace('_', ' ').title()}",
            description=f"Original Query: {state.user_query}\n\nConfidence: {state.response_confidence:.2f}\nReason: {state.escalation_reason}",
            customer_name="Customer",
            customer_email="customer@example.com",
            priority="high"
        )
        
        if escalation_result.get("success"):
            state.ticket_id = escalation_result.get("ticket_id", "")
            state.generated_response = f"""Thank you for reaching out. Your inquiry requires our human support team's attention.

I've created a support ticket ({state.ticket_id}) for you, and a specialist will respond within the next 24 hours.

Escalation Reason: {state.escalation_reason}

You can track your ticket using the reference number: {state.ticket_id}

We appreciate your patience!"""
            logger.info(f"✓ Escalation ticket created: {state.ticket_id}")
        
        return state

class ConversationMemory:
    """Manages conversation history for context."""
    
    def __init__(self, max_messages: int = 10):
        """Initialize memory."""
        self.max_messages = max_messages
        self.messages: List[Dict] = []
    
    def add_message(self, role: str, content: str):
        """Add message to history."""
        self.messages.append({
            "role": role,
            "content": content,
            "timestamp": datetime.now().isoformat()
        })
        
        # Trim old messages
        if len(self.messages) > self.max_messages * 2:
            self.messages = self.messages[-self.max_messages:]
    
    def get_context(self) -> str:
        """Get conversation context."""
        if not self.messages:
            return ""
        
        context = "Previous conversation:\n"
        for msg in self.messages[-self.max_messages:]:
            context += f"{msg['role']}: {msg['content']}\n"
        return context

class SupportAgentWorkflow:
    """Orchestrates the complete support agent workflow using LangGraph."""
    
    def __init__(self, llm, rag_retriever, tools, confidence_threshold: float = 0.6):
        """
        Initialize workflow.
        
        Args:
            llm: Language model instance
            rag_retriever: RAG retriever instance
            tools: Tools module
            confidence_threshold: Threshold for escalation
        """
        self.llm = llm
        self.rag_retriever = rag_retriever
        self.tools = tools
        self.confidence_threshold = confidence_threshold
        self.memory = ConversationMemory()
        
        # Build the graph
        self.graph = self._build_graph()
        self.compiled_graph = self.graph.compile()
        logger.info("✓ Support agent workflow initialized")
    
    def _build_graph(self):
        """Build LangGraph workflow."""
        graph = StateGraph(AgentState)
        
        # Add nodes
        graph.add_node(
            "intent_classification",
            lambda state: IntentClassificationAgent.classify(state, self.llm)
        )
        
        graph.add_node(
            "knowledge_retrieval",
            lambda state: KnowledgeRetrievalAgent.retrieve(state, self.rag_retriever)
        )
        
        graph.add_node(
            "response_generation",
            lambda state: ResponseGenerationAgent.generate(state, self.llm)
        )
        
        graph.add_node(
            "action",
            lambda state: ActionAgent.act(state, self.tools)
        )
        
        graph.add_node(
            "confidence_evaluation",
            lambda state: ConfidenceEvaluationAgent.evaluate(state, self.confidence_threshold)
        )
        
        graph.add_node(
            "escalation",
            lambda state: EscalationAgent.escalate(state, self.tools)
        )
        
        # Add edges
        graph.add_edge("intent_classification", "knowledge_retrieval")
        graph.add_edge("knowledge_retrieval", "response_generation")
        graph.add_edge("response_generation", "action")
        graph.add_edge("action", "confidence_evaluation")
        
        # Conditional edge based on confidence
        graph.add_conditional_edges(
            "confidence_evaluation",
            lambda state: "escalation" if state.should_escalate else "end",
            {"escalation": "escalation", "end": END}
        )
        
        graph.add_edge("escalation", END)
        
        # Set entry point
        graph.set_entry_point("intent_classification")
        
        logger.info("✓ LangGraph workflow built successfully")
        return graph
    
    def process_query(self, user_query: str) -> Dict:
        """
        Process user query through the workflow.
        
        Args:
            user_query: User's query
            
        Returns:
            Final response and metadata
        """
        try:
            logger.info(f"\n{'='*60}")
            logger.info(f"Processing query: {user_query[:100]}...")
            logger.info(f"{'='*60}")
            
            # Create initial state
            initial_state = AgentState(user_query=user_query)
            initial_state.conversation_history = self.memory.messages.copy()
            
            # Execute workflow
            final_state = self.compiled_graph.invoke(initial_state)
            
            # Add to conversation memory
            self.memory.add_message("user", user_query)
            self.memory.add_message("assistant", final_state.generated_response)
            
            # Prepare response
            response = {
                "response": final_state.generated_response,
                "intent": final_state.intent,
                "confidence": final_state.response_confidence,
                "escalated": final_state.should_escalate,
                "ticket_id": final_state.ticket_id,
                "metadata": {
                    "intent_confidence": final_state.intent_confidence,
                    "documents_retrieved": len(final_state.retrieved_documents),
                    "action_performed": final_state.action_performed,
                }
            }
            
            logger.info(f"✓ Query processed successfully")
            logger.info(f"{'='*60}\n")
            
            return response
        
        except Exception as e:
            logger.error(f"Error processing query: {str(e)}")
            return {
                "response": f"I apologize, but I encountered an error: {str(e)}. Please try again.",
                "intent": "error",
                "confidence": 0.0,
                "escalated": True,
                "ticket_id": "",
                "metadata": {"error": str(e)}
            }

# Global workflow instance
_workflow = None

def get_support_workflow(llm, rag_retriever, tools, confidence_threshold: float = 0.6) -> SupportAgentWorkflow:
    """Get or create support workflow instance."""
    global _workflow
    
    if _workflow is None:
        _workflow = SupportAgentWorkflow(llm, rag_retriever, tools, confidence_threshold)
    
    return _workflow
