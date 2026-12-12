# Memory architecture

## Purpose

Show how conversational context, structured records and retrieval are represented.

```mermaid
flowchart LR
  CHAT[Chat / agent] --> MEM[Memory service]
  MEM --> SQL[(SQL Memory records)]
  MEM --> CHROMA[(Chroma collections)]
  DOC[Knowledge upload] --> CHUNK[Parse and chunk]
  CHUNK --> VEC[Local hash embedding]
  VEC --> CHROMA
  QUERY[User query] --> SEARCH[Scoped retrieval]
  CHROMA --> SEARCH
  SQL --> SEARCH
  SEARCH --> CONTEXT[Context to agent]
```

## Components

`backend/app/services/memory.py` manages conversation/fact memory and SQL fallback. `backend/app/services/rag.py` handles document ingestion and retrieval. SQLAlchemy models define structured memory and application data; ChromaDB persists vector collections. `backend/app/services/local_embeddings.py` implements a local hash embedding function.

## Inputs and outputs

Memory inputs may be facts/conversation information; RAG inputs are supported uploaded documents. Retrieval returns matching records/chunks and source metadata for the agent. The system also maintains normal sessions/messages independently.

## Limits

Hash embeddings are not neural semantic embeddings and quality is not benchmarked. Chroma availability/fallback behavior differs between memory and RAG; do not imply RAG always has a SQL substitute. Retrieved documents should be treated as untrusted content.
