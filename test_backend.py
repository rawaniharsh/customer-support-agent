#!/usr/bin/env python3
"""
Test script for the Support Agent backend.
Tests connectivity, RAG retrieval, and workflow execution.
"""

import time
import sys
from pathlib import Path

# Add backend to path
backend_path = Path(__file__).parent / "backend"
sys.path.insert(0, str(backend_path.parent))

def test_health_check():
    """Test API health endpoint."""
    print("\n" + "="*60)
    print("TEST 1: Health Check")
    print("="*60)
    
    try:
        import requests
        response = requests.get("http://localhost:8000/health", timeout=5)
        if response.status_code == 200:
            print("✓ Health check passed")
            print(f"  Status: {response.json()['status']}")
            return True
        else:
            print(f"✗ Health check failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Cannot connect to backend: {str(e)}")
        print("  Make sure backend is running: ./run_backend.sh")
        return False

def test_chat_endpoint():
    """Test chat endpoint."""
    print("\n" + "="*60)
    print("TEST 2: Chat Endpoint")
    print("="*60)
    
    try:
        import requests
        
        queries = [
            "What is your refund policy?",
            "How much does shipping cost?",
            "I need help with my account",
            "The app keeps crashing"
        ]
        
        for query in queries:
            print(f"\nQuery: {query}")
            
            response = requests.post(
                "http://localhost:8000/chat",
                json={"message": query},
                timeout=30
            )
            
            if response.status_code == 200:
                data = response.json()
                print(f"✓ Response received")
                print(f"  Intent: {data['intent']}")
                print(f"  Confidence: {data['confidence']:.2f}")
                print(f"  Escalated: {data['escalated']}")
                print(f"  Response: {data['response'][:150]}...")
            else:
                print(f"✗ Request failed: {response.status_code}")
                return False
        
        return True
    except Exception as e:
        print(f"✗ Chat endpoint test failed: {str(e)}")
        return False

def test_ticket_creation():
    """Test ticket creation endpoint."""
    print("\n" + "="*60)
    print("TEST 3: Ticket Creation")
    print("="*60)
    
    try:
        import requests
        
        payload = {
            "title": "Test Support Ticket",
            "description": "This is a test ticket from the test script",
            "priority": "medium",
            "customer_name": "Test User",
            "customer_email": "test@example.com"
        }
        
        response = requests.post(
            "http://localhost:8000/create-ticket",
            json=payload,
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✓ Ticket created successfully")
            print(f"  Ticket ID: {data['ticket_id']}")
            print(f"  Message: {data['message']}")
            return True
        else:
            print(f"✗ Ticket creation failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Ticket creation test failed: {str(e)}")
        return False

def test_order_tracking():
    """Test order tracking endpoint."""
    print("\n" + "="*60)
    print("TEST 4: Order Tracking")
    print("="*60)
    
    try:
        import requests
        
        response = requests.get(
            "http://localhost:8000/orders/ORD-123456/track",
            timeout=10
        )
        
        if response.status_code == 200:
            data = response.json()
            print("✓ Order tracking data retrieved")
            print(f"  Status: {data['status']}")
            print(f"  Tracking #: {data['tracking_number']}")
            print(f"  Estimated Delivery: {data['estimated_delivery']}")
            return True
        else:
            print(f"✗ Order tracking failed: {response.status_code}")
            return False
    except Exception as e:
        print(f"✗ Order tracking test failed: {str(e)}")
        return False

def test_rag_retrieval():
    """Test RAG retrieval directly."""
    print("\n" + "="*60)
    print("TEST 5: RAG Retrieval")
    print("="*60)
    
    try:
        from backend.rag.ingestion import get_rag_retriever
        
        print("Initializing RAG retriever...")
        retriever = get_rag_retriever()
        
        query = "What is your refund policy?"
        print(f"\nQuery: {query}")
        
        result = retriever.retrieve(query)
        
        if result['num_documents'] > 0:
            print(f"✓ Retrieved {result['num_documents']} documents")
            print(f"\nContext preview:")
            print(result['context'][:300] + "...")
            return True
        else:
            print("✗ No documents retrieved")
            return False
    except Exception as e:
        print(f"✗ RAG retrieval test failed: {str(e)}")
        return False

def test_workflow():
    """Test the complete workflow."""
    print("\n" + "="*60)
    print("TEST 6: Complete Workflow")
    print("="*60)
    
    try:
        from backend.config.llm import get_llm
        from backend.rag.ingestion import get_rag_retriever
        from backend.agents.workflow import get_support_workflow
        import backend.tools.actions as tools
        
        print("Initializing components...")
        print("  - LLM...")
        llm = get_llm()
        print("  - RAG retriever...")
        rag_retriever = get_rag_retriever()
        print("  - Workflow...")
        workflow = get_support_workflow(llm, rag_retriever, tools)
        
        test_queries = [
            "I want a refund",
            "How do I reset my password?",
            "My product arrived damaged"
        ]
        
        for query in test_queries:
            print(f"\nProcessing: {query}")
            result = workflow.process_query(query)
            print(f"✓ Response: {result['response'][:100]}...")
        
        return True
    except Exception as e:
        print(f"✗ Workflow test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests."""
    print("\n")
    print("╔════════════════════════════════════════════════════════════╗")
    print("║   Support Agent Backend Test Suite                         ║")
    print("╚════════════════════════════════════════════════════════════╝")
    
    results = []
    
    # Test 1: Health Check
    results.append(("Health Check", test_health_check()))
    
    # If health check passes, run other tests
    if results[0][1]:
        results.append(("Chat Endpoint", test_chat_endpoint()))
        results.append(("Ticket Creation", test_ticket_creation()))
        results.append(("Order Tracking", test_order_tracking()))
    
    # Test 5: RAG Retrieval (offline test)
    results.append(("RAG Retrieval", test_rag_retrieval()))
    
    # Test 6: Workflow (offline test)
    results.append(("Complete Workflow", test_workflow()))
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{status}: {test_name}")
    
    print(f"\nTotal: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n✅ All tests passed! System is ready.")
        return 0
    else:
        print(f"\n⚠️  {total - passed} test(s) failed. Please check the logs.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
