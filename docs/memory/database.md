# Database architecture

## Purpose

Summarize persistent relational entities and the adjacent vector store.

## Relational database

SQLAlchemy models and migrations provide structured records. The audited default is SQLite. Entities include users, sessions/messages, tasks, memories, tool approvals, audit records, reminders, calendar events, notifications and automation state/history. The repository uses migrations under the backend tree; inspect the deployed migration state before upgrades.

## Vector database

ChromaDB persists conversation/fact memory and knowledge chunks. The implementation uses a local hash embedding function. SQL fallback is described for memory; this should not be generalized to every RAG operation.

## Configuration and limits

PostgreSQL appears in configurable/dependency-level references but was not established as the active production runtime. Redis appears as dependency/configuration material, not confirmed runtime architecture. SQLite and local data directories can contain sensitive personal information; do not attach them to public issues.

References: `backend/app/core/database.py`, `backend/app/models/`, migration modules and `backend/app/services/{memory.py,rag.py}`.
