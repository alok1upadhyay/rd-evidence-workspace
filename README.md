# R&D Evidence Workspace

## Project Overview

The R&D Evidence Workspace is an enterprise research document intelligence platform designed to manage and process research documents. Its core functionalities include document upload, text extraction, intelligent text chunking, and storage of both original documents and their processed chunks for efficient retrieval and analysis.

## Application Architecture

```
+----------------+
|  User / Client |
+----------------+
        |
        | (API Requests: Upload, Create, Get, Update, Delete Documents)
        V
+-----------------------------------+
|  FastAPI Application (main.py)    |
|  - Routes requests to specific    |
|    routers                        |
+-----------------------------------+
        |
        |
        +----------------------------------+---------------------------------+
        |                                  |                                 |
        V                                  V                                 V
+-------------------------+    +-------------------------+   +-------------------------+
| API Router (upload.py)  |    | API Router (documents.py)|   |    API Schemas (schemas.py) |
| - Handles file uploads  |    | - CRUD for Documents    |   |    - Data validation,     |
| - Calls Text Extraction |    | - Retrieves Document    |   |      serialization        |
+-------------------------+    |   Chunks                |   +-------------------------+
        |                      +-------------------------+
        |                            |
        |                            |
        V                            V
+-------------------------------------------------+
|          Document Service (document_service.py) |
|          - Orchestrates document creation,      |
|            ingestion, retrieval, update, delete |
|          - Manages transactions (commit/rollback)|
+-------------------------------------------------+
        |
        |
        +--------------------------+--------------------------------------------------+
        |                          |                                                  |
        V                          V                                                  V
+-------------------------+    +---------------------------------+   +-------------------------------------+
| Text Chunking Service   |    | Document Chunk Service          |   |  Document Repository                |
| (text_chunking_service.py)|    | (document_chunk_service.py)   |   |  (document_repository.py)           |
| - Tokenizes text        |    | - Manages document chunks       |   |  - Direct CRUD for Document model   |
| - Splits into chunks    |    |   (creation, retrieval)         |   |  - Uses SQLAlchemy, AsyncSession    |
| - Uses AutoTokenizer    |    | - Talks to Document Chunk Repo  |   +-------------------------------------+
+-------------------------+    +---------------------------------+
                                         |
                                         |
                                         V
                                +-------------------------------------+
                                |  Document Chunk Repository          |
                                |  (document_chunk_repository.py)     |
                                |  - Direct CRUD for DocumentChunk model|
                                |  - Uses SQLAlchemy, AsyncSession    |
                                +-------------------------------------+
                                         |
                                         |
                                         V
+-------------------------------------------------------------------------------------------------+
|                                 Database (db/models.py, db/session.py)                          |
| - `db/models.py`: Defines `Document` and `DocumentChunk` tables and their relationships (SQLAlchemy ORM)|
| - `db/session.py`: Sets up asynchronous database engine and session management                 |
+-------------------------------------------------------------------------------------------------+
```

### Key Architectural Components and Their Roles

*   **FastAPI (`api/main.py`)**: The core web framework, serving as the entry point for the API and handling request routing to various endpoints.
*   **API Routers (`api/routers/documents.py`, `api/routers/upload.py`)**: These modules define specific API endpoints.
    *   `upload.py`: Manages file upload requests, extracting text content for processing.
    *   `documents.py`: Provides Create, Read, Update, and Delete (CRUD) operations for documents and allows retrieval of their associated text chunks.
*   **API Schemas (`api/schemas.py`)**: Utilizes Pydantic models to ensure consistent data validation, serialization, and deserialization for all API requests and responses.
*   **Services (`services/document_service.py`, `services/document_chunk_service.py`, `services/text_chunking_service.py`)**: This layer encapsulates the application's business logic.
    *   `document_service.py`: Orchestrates document lifecycle operations, including creation, ingestion, retrieval, updates, and deletion. It also manages database transactions.
    *   `document_chunk_service.py`: Manages the creation and retrieval of document chunks, interacting with the `Document Chunk Repository`.
    *   `text_chunking_service.py`: A specialized service responsible for tokenizing raw text and splitting it into smaller, overlapping chunks using a pre-trained tokenizer.
*   **Repositories (`repositories/document_repository.py`, `repositories/document_chunk_repository.py`)**: These modules provide an abstraction layer for direct database interactions.
    *   `document_repository.py`: Handles CRUD operations specifically for the `Document` model.
    *   `document_chunk_repository.py`: Handles CRUD operations specifically for the `DocumentChunk` model.
    Both utilize SQLAlchemy with `AsyncSession`.
*   **Database (`db/models.py`, `db/session.py`)**:
    *   `db/models.py`: Defines the database schema using SQLAlchemy's Object-Relational Mapper (ORM), detailing the `Document` and `DocumentChunk` tables and their relationships.
    *   `db/session.py`: Configures the asynchronous database engine and manages the lifecycle of database sessions.

### Data Flow / Process Overview

#### Document Upload/Creation:
1.  **Request Initiation**: A user or client initiates a document upload via `POST /upload` (providing a file) or directly creates a document via `POST /documents` (providing `title` and `content`).
2.  **Text Extraction (for Uploads)**: If an upload, `upload.py` extracts the textual content from the file.
3.  **Service Orchestration**:
    *   For uploads, `document_service.ingest_document` is invoked.
    *   For direct creation, `document_service.create_document` is invoked.
4.  **Document Record Creation**: A new `Document` record is created in the database via `document_repository.create_document`.
5.  **Text Chunking (for Ingestion)**: In the `ingest_document` flow, the document's content is sent to `text_chunking_service` for tokenization and splitting into `DocumentChunk`s.
6.  **Chunk Record Creation**: The generated `DocumentChunk`s are saved to the database via `document_chunk_service.create_chunks`, linked to the newly created `Document`.
7.  **Atomic Transaction**: All database operations (Document and its Chunks) are committed in a single, atomic transaction; ensuring data consistency or full rollback on failure.

#### Document Retrieval:
1.  **Request Initiation**: A user requests documents (e.g., `GET /documents` for all, or `GET /documents/{document_id}` for a specific one).
2.  **Router Handling**: The `documents.py` router directs the request to `document_service`.
3.  **Data Fetching**: `document_service` retrieves the requested document(s) from `document_repository`.
4.  **Response**: The results are returned to the user, formatted according to the `DocumentResponse` schema.

#### Document Chunk Retrieval:
1.  **Request Initiation**: A user requests chunks for a specific document (e.g., `GET /documents/{document_id}/chunks`).
2.  **Router Handling**: The `documents.py` router directs the request to `document_chunk_service`.
3.  **Data Fetching**: `document_chunk_service` retrieves the relevant chunks from `document_chunk_repository`.
4.  **Response**: The results are returned to the user, formatted according to the `DocumentChunkResponse` schema.

### Key Technologies and Dependencies

*   **Programming Language**: Python
*   **Web Framework**: FastAPI
*   **ORM**: SQLAlchemy (with Asyncio extensions)
*   **Database**: PostgreSQL (assumed based on configuration)
*   **Data Validation**: Pydantic
*   **Text Processing**: Hugging Face `transformers` library (for tokenization, specifically using `BAAI/bge-small-en-v1.5` tokenizer)

### Development & Deployment Notes

*   **Local Setup**: Ensure Python environment is set up (e.g., `venv`), and dependencies are installed (`pip install -r requirements.txt`).
*   **Running Locally**: Instructions for starting the FastAPI application.
*   **Database Migrations**: (If applicable) Mention the tool used for database schema management (e.g., Alembic) and how to run migrations.
