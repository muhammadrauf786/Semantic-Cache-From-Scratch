# Product Requirements Document (PRD)

**Project Title:** Python Custom Semantic Cache (Semantic Cache From Scratch)
**Category:** Python & Go - Advanced AI & Custom Engines
**Target Audience:** Machine Learning Engineers, API Optimizers.

## 1. Executive Summary & Objective
LLM calls are expensive and slow. Traditional caching (like Redis) only works for exact string matches. A Semantic Cache stores previous LLM queries and their embeddings. When a new query arrives, it calculates the cosine similarity against the cache. If the new query is semantically similar to a previous one (e.g., "How to install python?" vs "Guide to python installation"), it returns the cached response instantly without hitting the LLM API.

## 2. Core Features & Capabilities
- **Semantic Matching:** Uses mock embeddings and cosine similarity to find nearest matches in the cache.
- **Thresholding:** Only returns a cached response if the similarity score is above a predefined threshold (e.g., 0.90).
- **Cache Miss Handling:** If no match is found, simulates a slow LLM call, then saves the new query/response to the cache.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Key Libraries:** `numpy`

### 3.1 Required Directory Structure
```text
Semantic_Cache_From_Scratch/
├── Semantic_Cache_From_Scratch_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   └── semantic_cache.py
└── tests/
    └── test_semantic_cache.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** API Optimization / Cost Reduction.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Initial setup for Semantic Cache`.
  - **Commit 2:** Message: `Implement cosine similarity check`.
  - **Commit 3:** Message: `Add threshold logic and cache insertion`.

## 5. Security & Edge Cases
- **Stale Data:** Real implementations need a TTL (Time-to-Live) to clear old cache entries. This project should include a simple mock or comment to show where eviction logic goes.
