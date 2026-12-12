# Long-term memory and RAG

## Purpose

Explain the distinction between user memory and document knowledge retrieval.

## Long-term memory

The memory service stores structured memory through SQL and can use Chroma collections for retrieval. The source audit describes SQL as fallback/source of truth for memory retrieval. User scoping and fallback behavior must be checked against the deployed source revision.

## RAG document path

The knowledge API accepts supported documents; the RAG service parses and chunks them, indexes content in Chroma and retrieves relevant chunks for a query. Source/document identifiers accompany retrieval. The audited design labels uploaded knowledge as untrusted input.

## Dependencies and limitations

ChromaDB and the configured local hash embedding function support the inspected path. Local hash embeddings do not establish semantic-model quality. Research identifies no fake-context fallback for RAG. Document parsing depends on supported formats and optional libraries.

References: `backend/app/services/memory.py`, `rag.py`, `local_embeddings.py`, `backend/app/api/knowledge.py`.
