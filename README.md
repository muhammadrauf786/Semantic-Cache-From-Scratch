# Semantic Cache From Scratch: Cosine Threshold Lookup in Python

A small semantic cache in Python: store query vectors with their answers, find the nearest stored vector by cosine similarity, and return the stored answer only when the best score clears a threshold.

Full write-up: https://muhammadrauf.com/semantic-cache-python-llm/

## Scope, read first

The cache loop is real, the embedding is not. The demo embedding seeds NumPy random generation with the sum of character codes and returns five positive random numbers, so anagrams match exactly and unrelated questions can hit. In the verified demo run, a paraphrase missed at 0.9301, the best Python IDE question false hit at 0.9804 and received an installation answer, and an installation guide missed at 0.9479, all at threshold 0.95. Learn threshold mechanics here. Do not connect this to a paid model.

## Features

- Nearest neighbour lookup over stored vectors with cosine similarity
- Threshold gate, default 0.90, demo uses 0.95
- Miss handling in the demo: simulated two second LLM call, then store
- Python 3.9+, NumPy only, two unit tests

## Installation

```bash
git clone https://github.com/muhammadrauf786/Semantic-Cache-From-Scratch.git
cd Semantic-Cache-From-Scratch
pip install -r requirements.txt
python src/semantic_cache.py
```

## Usage

Create a cache, put a query with its embedding vector and answer, then get with a new query vector. A hit returns the stored answer and score. A miss returns no answer and the best score seen. Replace the mock embedding with a real embedding model before any real use, and scope entries by tenant, model, and prompt version.

## Testing

```bash
python -m unittest discover -s tests -v
```

Verified 2026-12-27: 2 tests run, 2 pass. They cover an exact vector hit and an orthogonal vector miss only.

## Limitations

- Mock embedding is character sum seeded randomness, not meaning: anagrams identical, false hits expected
- No real embedding model, verifier, or threshold tuning data
- No expiry, eviction, capacity limit, delete, update, deduplication, or persistence: restart loses everything
- Linear scan over parallel lists, no nearest neighbour index, no metadata scoping
- Threshold is not validated: 0 or negative always hits, above 1 or NaN never hits
- Dimension mismatch raises a raw NumPy ValueError instead of a safe miss
- Query text argument in get is ignored, only the vector matters
- Empty string answers are falsy and demo style checks treat them as misses
- Mock embedding reseeds global NumPy random state

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Real embeddings, scoping, expiry, and false hit measurement are the cleanest first contributions.

## License

MIT License. See the `LICENSE` file for details. Copyright holder Shahzad Sial as stated in that file.

Maintainer: Muhammad Rauf. Related LLM and AI automation work: https://muhammadrauf.com/ai-solutions/
