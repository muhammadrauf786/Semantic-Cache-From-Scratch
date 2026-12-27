# Contributing

Thanks for your interest in Semantic Cache From Scratch.

## Setup

- Python 3.9 or newer
- `pip install -r requirements.txt`
- `python src/semantic_cache.py`
- `python -m unittest discover -s tests -v`

## Process

- Open an issue first for embedding, scoping, expiry, or threshold changes.
- Report false hit and false miss rates on labelled question pairs, not hit rate alone.
- Keep the mock embedding limits honest in README. Never present mock scores as semantic quality.
