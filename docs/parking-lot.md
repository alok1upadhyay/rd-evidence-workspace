# Engineering Parking Lot

## Rule

Non-blocking improvements must be recorded here rather than interrupting the current milestone.

Continue building forward unless an issue affects:

1. Correctness
2. Security
3. Data integrity
4. An architectural decision that is expensive to reverse

Review this list at milestone checkpoints.

## Deferred Improvements

### Backend foundation

- Improve transaction rollback and error handling.
- Add automated tests for CRUD services and API endpoints.
- Review consistent HTTP error responses.
- Review pagination and filtering for document listing.
- Establish clear module boundaries to support future service extraction.

### RAG and ingestion

- PDF and DOCX extraction.
- Document versioning and deduplication.
- Background ingestion processing.
- Embedding generation and retry handling.
- Hybrid search and reranking.
- RAG evaluation and observability.
- Token-aware chunking and chunk-quality evaluation.
- Embedding model versioning and re-embedding strategy.

### Future backend architecture

- Evaluate microservice extraction when independent scaling, deployment or ownership becomes necessary.
- Define service boundaries and API contracts.
- Evaluate asynchronous communication and event-driven ingestion.
- Introduce centralized logging, monitoring and distributed tracing when required.

### Future frontend architecture

- Evaluate microfrontend architecture.
- Identify independently deployable frontend domains.
- Define shared component, authentication and design-system contracts.
- Evaluate independent frontend deployment and integration strategies.

### Deployment and operations

- Evaluate affordable cloud hosting options.
- CI/CD automation.
- Secrets and environment management.
- Production database backups and recovery.
- Application monitoring and operational alerts.
