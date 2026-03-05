# Python Custom Semantic Cache (Semantic Cache From Scratch)

![License](https://img.shields.io/badge/license-MIT-blue.svg)

## Description
LLM API calls are expensive and slow. A Semantic Cache saves time and money by returning cached answers for queries that are *similar* to previous ones, even if they aren't exact string matches. This project implements a lightweight semantic cache from scratch using mock embeddings and cosine similarity.

## Features
- **Semantic Matching:** Calculates cosine similarity between incoming queries and cached queries.
- **Threshold Validation:** Returns a cached result only if similarity exceeds a strict threshold (e.g., 0.90).
- **Eviction Ready:** Includes logic structure for future TTL (Time-To-Live) cache invalidation.

## Setup
1. `pip install -r requirements.txt`

## Usage
Run the script to see how the semantic cache handles semantically identical vs. novel queries:
```bash
python src/semantic_cache.py
```
