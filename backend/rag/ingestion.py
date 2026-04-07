"""
Document ingestion and RAG pipeline for loading and processing company documentation.
"""
import os
from pathlib import Path
from typing import List, Dict
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from backend.config.settings import (
    COMPANY_DOCS_DIR,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    VECTOR_DB_PATH,
    EMBEDDING_MODEL,
    EMBEDDING_DEVICE,
    SIMILARITY_THRESHOLD,
    TOP_K_RETRIEVAL,
)
from backend.config.logger import logger

class DocumentIngestionPipeline:
    """Handles loading, processing, and storing documents in vector database."""
    
    def __init__(self):
        """Initialize the ingestion pipeline."""
        self.docs_dir = Path(COMPANY_DOCS_DIR)
        self.vector_db_path = Path(VECTOR_DB_PATH)
        self.vector_db_path.parent.mkdir(parents=True, exist_ok=True)
        
        # Initialize embeddings
        logger.info(f"Loading embeddings model: {EMBEDDING_MODEL}")
        self.embeddings = HuggingFaceEmbeddings(
            model_name=EMBEDDING_MODEL,
            model_kwargs={"device": EMBEDDING_DEVICE}
        )
        
        # Initialize text splitter
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            separators=["\n\n", "\n", " ", ""]
        )
        
        self.vector_store = None
        self.all_documents = []
    
    def load_documents(self) -> List:
        """
        Load all PDF documents from company_docs directory.
        
        Returns:
            List of loaded documents
        """
        documents = []
        
        if not self.docs_dir.exists():
            logger.warning(f"Company docs directory not found: {self.docs_dir}")
            return documents
        
        pdf_files = list(self.docs_dir.glob("*.pdf"))
        logger.info(f"Found {len(pdf_files)} PDF files in {self.docs_dir}")
        
        for pdf_file in pdf_files:
            try:
                logger.info(f"Loading document: {pdf_file.name}")
                loader = PyPDFLoader(str(pdf_file))
                docs = loader.load()
                documents.extend(docs)
                logger.info(f"✓ Loaded {len(docs)} pages from {pdf_file.name}")
            except Exception as e:
                logger.error(f"Error loading {pdf_file.name}: {str(e)}")
        
        return documents
    
    def process_documents(self, documents: List) -> List:
        """
        Split documents into chunks.
        
        Args:
            documents: List of documents to split
            
        Returns:
            List of document chunks
        """
        logger.info(f"Processing {len(documents)} documents into chunks...")
        chunks = self.text_splitter.split_documents(documents)
        logger.info(f"✓ Created {len(chunks)} document chunks")
        return chunks
    
    def create_vector_store(self, documents: List):
        """
        Create vector store with document embeddings.
        
        Args:
            documents: List of document chunks
        """
        logger.info(f"Creating vector store with {len(documents)} documents...")
        
        try:
            self.vector_store = Chroma.from_documents(
                documents=documents,
                embedding=self.embeddings,
                persist_directory=str(self.vector_db_path),
            )
            logger.info(f"✓ Vector store created successfully at {self.vector_db_path}")
            self.all_documents = documents
        except Exception as e:
            logger.error(f"Error creating vector store: {str(e)}")
            raise
    
    def ingest_all(self) -> bool:
        """
        Run complete ingestion pipeline: load, process, and store documents.
        
        Returns:
            True if successful, False otherwise
        """
        try:
            logger.info("=" * 60)
            logger.info("Starting document ingestion pipeline...")
            logger.info("=" * 60)
            
            # Load documents
            documents = self.load_documents()
            if not documents:
                logger.warning("No documents loaded!")
                return False
            
            # Process documents
            chunks = self.process_documents(documents)
            
            # Create vector store
            self.create_vector_store(chunks)
            
            logger.info("=" * 60)
            logger.info("✓ Document ingestion completed successfully!")
            logger.info("=" * 60)
            return True
        
        except Exception as e:
            logger.error(f"Document ingestion failed: {str(e)}")
            return False
    
    def get_or_create_vector_store(self):
        """
        Get existing vector store or create new one if documents have changed.
        
        Returns:
            Vector store instance
        """
        try:
            # Try to load existing vector store
            if self.vector_db_path.exists():
                logger.info(f"Loading existing vector store from {self.vector_db_path}")
                self.vector_store = Chroma(
                    embedding_function=self.embeddings,
                    persist_directory=str(self.vector_db_path),
                )
                logger.info("✓ Vector store loaded successfully")
                return self.vector_store
            else:
                # Create new vector store
                logger.info("Vector store not found, creating new one...")
                success = self.ingest_all()
                if not success:
                    raise Exception("Failed to ingest documents")
                return self.vector_store
        
        except Exception as e:
            logger.error(f"Error getting/creating vector store: {str(e)}")
            raise

class RAGRetriever:
    """Handles retrieval of relevant documents from vector store."""
    
    def __init__(self, ingestion_pipeline: DocumentIngestionPipeline):
        """
        Initialize the RAG retriever.
        
        Args:
            ingestion_pipeline: DocumentIngestionPipeline instance
        """
        self.vector_store = ingestion_pipeline.get_or_create_vector_store()
        self.retriever = self.vector_store.as_retriever(
            search_kwargs={
                "k": TOP_K_RETRIEVAL,
                "score_threshold": SIMILARITY_THRESHOLD
            }
        )
        logger.info(f"✓ RAG Retriever initialized (top_k={TOP_K_RETRIEVAL}, threshold={SIMILARITY_THRESHOLD})")
    
    def retrieve(self, query: str) -> Dict:
        """
        Retrieve relevant documents for a query.
        
        Args:
            query: User query
            
        Returns:
            Dictionary with retrieved documents and metadata
        """
        try:
            logger.info(f"Retrieving documents for query: {query[:100]}...")
            docs = self.retriever.invoke(query)
            
            # Format retrieved documents
            context = "\n\n---\n\n".join([
                f"Source: {doc.metadata.get('source', 'Unknown')}\nPage: {doc.metadata.get('page', 'N/A')}\n\n{doc.page_content}"
                for doc in docs
            ])
            
            logger.info(f"✓ Retrieved {len(docs)} relevant documents")
            
            return {
                "query": query,
                "context": context,
                "documents": docs,
                "num_documents": len(docs)
            }
        except Exception as e:
            logger.error(f"Error retrieving documents: {str(e)}")
            return {
                "query": query,
                "context": "",
                "documents": [],
                "num_documents": 0,
                "error": str(e)
            }

# Global instances
_ingestion_pipeline = None
_rag_retriever = None

def get_rag_retriever() -> RAGRetriever:
    """Get or create RAG retriever instance."""
    global _rag_retriever, _ingestion_pipeline
    
    if _rag_retriever is None:
        _ingestion_pipeline = DocumentIngestionPipeline()
        _rag_retriever = RAGRetriever(_ingestion_pipeline)
    
    return _rag_retriever
