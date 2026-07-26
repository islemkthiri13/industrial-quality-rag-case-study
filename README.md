# Industrial Quality RAG — Public Case Study

Public and non-confidential case study about designing a retrieval-augmented assistant for industrial quality documentation.

## Problem statement

Quality teams often navigate many controlled procedures, inspection guides, and corrective-action records. A RAG assistant can shorten search time while preserving traceability, but only when document versions, access rights, citations, and uncertainty are treated as core requirements.

This repository contains only fictional procedures and a generic reference design. It contains no employer code, documents, screenshots, product names, internal processes, data, or confidential architecture.

## Proposed solution

```mermaid
flowchart LR
  D[Fictional controlled documents] --> V[Version and access checks]
  V --> C[Section-aware chunking]
  C --> E[Embedding index]
  C --> L[Lexical index]
  Q[User question] --> H[Hybrid retrieval]
  E --> H
  L --> H
  H --> R[Reranking and evidence threshold]
  R --> A[Grounded answer]
  A --> X[Citations and audit event]
```

## Design principles

### Chunking

Preserve document identifier, revision, section heading, page, approval status, and effective date. Split at semantic headings before applying a size limit. Never mix revisions in one chunk.

### Embeddings and retrieval

Use an approved embedding model and test it on the actual vocabulary. Combine semantic and lexical retrieval so identifiers and exact requirements remain discoverable. Apply access filtering before returning text.

### Citations

Every material claim should link to the document, revision, page, and section used. The interface should make source inspection easier than accepting an unsupported summary.

### Hallucination reduction

Require a minimum evidence score, refuse when sources conflict or are absent, constrain generation to retrieved passages, and evaluate citation correctness separately from writing quality. Human approval remains mandatory for controlled decisions.

## Synthetic demonstration data

`data/synthetic-procedures` contains fictional procedures created solely for this public case study. They are not adapted from any employer document.

## Results: two clearly separated contexts

### A. Information stated in the CV

- Approximately 1,000 documents were indexed.
- An operational assistant was delivered.
- Approximately 90% of responses were validated by business teams.

No additional metric about that real experience is claimed here.

### B. Public synthetic demonstration

The repository test checks document labelling, revision metadata, citation fields, and confidentiality guardrails. It does not claim production performance. No retrieval score is published because this case study does not include a representative evaluation corpus.

## Technology choices

A production implementation can use Python, Pydantic, a vector index such as FAISS, lexical BM25, an OpenAI-compatible provider boundary, structured logs, pytest, and Ruff. Technology selection must follow the organization's security and deployment constraints.

## Installation and tests

This is a documentation case study; there is no runtime application and no API key.

```bash
python -m compileall .
python -m pip install pytest ruff
pytest
ruff check .
```

## Limitations and future improvements

The fictional corpus is intentionally tiny and cannot demonstrate production retrieval quality. A future public extension could add a larger synthetic benchmark, threat modelling, and a reproducible retrieval evaluator.

## Privacy and security

Never add real employer artifacts, names, screenshots, metrics beyond the explicitly disclosed CV statements, secrets, or personal data. Report concerns privately as described in `SECURITY.md`.

## License and author

MIT © 2026 Islem Kthiri · [Portfolio](https://cerulean-crepe-3cceae.netlify.app/)

