# TextFlow — Proposed Architecture

## Scope

This document describes a proposed modular architecture. Only the baseline preprocessing and frequency-analysis components are implemented in this repository today.

## Logical components

```mermaid
flowchart TD
    A[Text Input: pasted text or .txt] --> B[Ingestion Adapter]
    B --> C[Validation and Normalization]
    C --> D[Tokenizer]
    D --> E[Feature Extraction]
    E --> F[Analysis Modules]
    F --> G[Result Formatter]
    G --> H[JSON / Report Output]

    F -. future .-> I[Sentiment Model]
    F -. future .-> J[Entity Recognition]
    F -. future .-> K[Text Classifier]
    F -. future .-> L[Topic Model]
```

## Component responsibilities

| Component | Responsibility | Current status |
|---|---|---|
| Ingestion adapter | Read plain text from a file or request | Basic file input implemented |
| Validation / normalization | Handle empty input, normalize whitespace and case | Implemented |
| Tokenizer | Split text into word-like units | Simple regex tokenizer implemented |
| Feature extraction | Calculate token counts and frequent terms | Implemented |
| Analysis modules | Run optional NLP tasks | Extension interface proposed |
| Result formatter | Produce stable, machine-readable output | JSON output implemented |

## Suggested future deployment

A future hosted version could use a small REST API (for example, FastAPI), a browser-based interface, and a worker for longer-running model inference. Model and dataset versions should be recorded with each result. The initial prototype does not require a cloud account or external service.

## Data flow and privacy

- Process text only for the purpose stated to the user.
- Avoid retaining submitted text by default in a hosted implementation.
- Do not log raw user text or secrets.
- Add access controls, retention settings, and deletion mechanisms before handling real user data.
- Use synthetic or licensed examples during development.
