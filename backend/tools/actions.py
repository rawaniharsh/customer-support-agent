"""
Tools for the support agent to perform actions like creating tickets and retrieving order information.
"""
from datetime import datetime
from typing import Dict, List
import uuid
from pydantic import BaseModel
from backend.config.logger import logger

# In-memory databases (in production, use actual databases)
SUPPORT_TICKETS_DB: Dict[str, Dict] = {}
ORDERS_DB: Dict[str, Dict] = {}
ACCOUNTS_DB: Dict[str, Dict] = {
    "ACC001": {
        "account_id": "ACC001",
        "name": "John Doe",
        "email": "john@example.com",
        "status": "active",
        "subscription": "premium",
        "created_at": "2024-01-15"
    },
    "ACC002": {
        "account_id": "ACC002",
        "name": "Jane Smith",
        "email": "jane@example.com",
        "status": "active",
        "subscription": "basic",
        "created_at": "2024-02-01"
    }
}

class SupportTicket(BaseModel):
    """Support ticket model."""
    ticket_id: str
    title: str
    description: str
    priority: str  # low, medium, high, urgent
    status: str  # open, in_progress, resolved, closed
    created_at: str
    updated_at: str
    customer_name: str
    customer_email: str

class Order(BaseModel):
    """Order model."""
    order_id: str
    customer_id: str
    total_amount: float
    status: str  # pending, processing, shipped, delivered, cancelled
    created_at: str
    items: List[Dict]

class TicketTool:
    """Tool for creating and managing support tickets."""
    
    @staticmethod
    def create_ticket(
        title: str,
        description: str,
        customer_name: str,
        customer_email: str,
        priority: str = "medium"
    ) -> Dict:
        """
        Create a new support ticket.
        
        Args:
            title: Ticket title
            description: Ticket description
            customer_name: Customer name
            customer_email: Customer email
            priority: Priority level (low, medium, high, urgent)
            
        Returns:
            Created ticket information
        """
        ticket_id = f"TICK-{uuid.uuid4().hex[:8].upper()}"
        timestamp = datetime.now().isoformat()
        
        ticket = {
            "ticket_id": ticket_id,
            "title": title,
            "description": description,
            "priority": priority,
            "status": "open",
            "created_at": timestamp,
            "updated_at": timestamp,
            "customer_name": customer_name,
            "customer_email": customer_email,
        }
        
        SUPPORT_TICKETS_DB[ticket_id] = ticket
        logger.info(f"✓ Support ticket created: {ticket_id}")
        
        return {
            "success": True,
            "ticket_id": ticket_id,
            "message": f"Support ticket {ticket_id} created successfully. You will receive updates at {customer_email}",
            "ticket": ticket
        }
    
    @staticmethod
    def get_ticket(ticket_id: str) -> Dict:
        """
        Retrieve ticket information.
        
        Args:
            ticket_id: Ticket ID
            
        Returns:
            Ticket information or error
        """
        ticket = SUPPORT_TICKETS_DB.get(ticket_id)
        
        if ticket:
            logger.info(f"Retrieved ticket: {ticket_id}")
            return {"success": True, "ticket": ticket}
        else:
            logger.warning(f"Ticket not found: {ticket_id}")
            return {"success": False, "error": f"Ticket {ticket_id} not found"}
    
    @staticmethod
    def list_tickets(status: str = None) -> Dict:
        """
        List tickets, optionally filtered by status.
        
        Args:
            status: Filter by status
            
        Returns:
            List of tickets
        """
        tickets = list(SUPPORT_TICKETS_DB.values())
        
        if status:
            tickets = [t for t in tickets if t["status"] == status]
        
        logger.info(f"Retrieved {len(tickets)} tickets")
        return {"success": True, "tickets": tickets, "count": len(tickets)}

class OrderTool:
    """Tool for retrieving order information."""
    
    @staticmethod
    def get_order(order_id: str) -> Dict:
        """
        Retrieve order information.
        
        Args:
            order_id: Order ID
            
        Returns:
            Order information or error
        """
        order = ORDERS_DB.get(order_id)
        
        if order:
            logger.info(f"Retrieved order: {order_id}")
            return {"success": True, "order": order}
        else:
            # Mock order data for demonstration
            logger.info(f"Generating mock order: {order_id}")
            mock_order = {
                "order_id": order_id,
                "customer_id": "CUST001",
                "total_amount": 199.99,
                "status": "shipped",
                "created_at": "2024-03-10",
                "items": [
                    {"product_id": "PROD001", "name": "Wireless Headphones", "quantity": 1, "price": 199.99}
                ],
                "tracking_number": f"TRK-{uuid.uuid4().hex[:8].upper()}"
            }
            return {"success": True, "order": mock_order}
    
    @staticmethod
    def track_order(order_id: str) -> Dict:
        """
        Get order tracking information.
        
        Args:
            order_id: Order ID
            
        Returns:
            Tracking information
        """
        order = ORDERS_DB.get(order_id)
        
        if order:
            tracking = {
                "order_id": order_id,
                "status": order.get("status"),
                "tracking_number": order.get("tracking_number", f"TRK-{uuid.uuid4().hex[:8].upper()}"),
                "estimated_delivery": "2024-03-20",
                "last_update": datetime.now().isoformat()
            }
        else:
            # Mock tracking
            tracking = {
                "order_id": order_id,
                "status": "in_transit",
                "tracking_number": f"TRK-{uuid.uuid4().hex[:8].upper()}",
                "estimated_delivery": "2024-03-20",
                "last_update": datetime.now().isoformat()
            }
        
        logger.info(f"Retrieved tracking for order: {order_id}")
        return {"success": True, "tracking": tracking}
    
    @staticmethod
    def cancel_order(order_id: str) -> Dict:
        """
        Cancel an order.
        
        Args:
            order_id: Order ID
            
        Returns:
            Cancellation result
        """
        order = ORDERS_DB.get(order_id)
        
        if order and order["status"] in ["pending", "processing"]:
            order["status"] = "cancelled"
            ORDERS_DB[order_id] = order
            logger.info(f"Order cancelled: {order_id}")
            return {
                "success": True,
                "message": f"Order {order_id} has been successfully cancelled. A refund will be processed within 5-7 business days."
            }
        elif order:
            logger.warning(f"Cannot cancel order {order_id} - status is {order['status']}")
            return {
                "success": False,
                "error": f"Cannot cancel order {order_id} - current status is {order['status']}"
            }
        else:
            return {"success": False, "error": f"Order {order_id} not found"}

class AccountTool:
    """Tool for retrieving account information."""
    
    @staticmethod
    def get_account_info(account_id: str) -> Dict:
        """
        Retrieve account information.
        
        Args:
            account_id: Account ID
            
        Returns:
            Account information or error
        """
        account = ACCOUNTS_DB.get(account_id)
        
        if account:
            logger.info(f"Retrieved account info: {account_id}")
            return {"success": True, "account": account}
        else:
            logger.warning(f"Account not found: {account_id}")
            return {"success": False, "error": f"Account {account_id} not found"}
    
    @staticmethod
    def update_account_status(account_id: str, status: str) -> Dict:
        """
        Update account status.
        
        Args:
            account_id: Account ID
            status: New status
            
        Returns:
            Update result
        """
        account = ACCOUNTS_DB.get(account_id)
        
        if account:
            old_status = account["status"]
            account["status"] = status
            ACCOUNTS_DB[account_id] = account
            logger.info(f"Account {account_id} status updated: {old_status} -> {status}")
            return {"success": True, "message": f"Account status updated to {status}"}
        else:
            logger.warning(f"Account not found: {account_id}")
            return {"success": False, "error": f"Account {account_id} not found"}

class SearchTool:
    """Tool for searching knowledge base directly."""
    
    @staticmethod
    def search_knowledge_base(query: str) -> Dict:
        """
        Search the knowledge base (simulated).
        
        Args:
            query: Search query
            
        Returns:
            Search results
        """
        logger.info(f"Searching knowledge base for: {query}")
        # This will be integrated with RAG retriever
        return {
            "success": True,
            "query": query,
            "message": "Use RAG retriever for actual search"
        }

# Tool registry
AVAILABLE_TOOLS = {
    "create_ticket": TicketTool.create_ticket,
    "get_ticket": TicketTool.get_ticket,
    "list_tickets": TicketTool.list_tickets,
    "get_order": OrderTool.get_order,
    "track_order": OrderTool.track_order,
    "cancel_order": OrderTool.cancel_order,
    "get_account_info": AccountTool.get_account_info,
    "update_account_status": AccountTool.update_account_status,
}

def execute_tool(tool_name: str, **kwargs) -> Dict:
    """
    Execute a tool by name.
    
    Args:
        tool_name: Name of the tool
        **kwargs: Tool arguments
        
    Returns:
        Tool execution result
    """
    if tool_name not in AVAILABLE_TOOLS:
        logger.error(f"Tool not found: {tool_name}")
        return {"success": False, "error": f"Tool {tool_name} not found"}
    
    try:
        tool_func = AVAILABLE_TOOLS[tool_name]
        result = tool_func(**kwargs)
        logger.info(f"✓ Tool executed: {tool_name}")
        return result
    except Exception as e:
        logger.error(f"Error executing tool {tool_name}: {str(e)}")
        return {"success": False, "error": str(e)}
