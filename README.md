# Learn Search Engine

A learning project about how text search works, built step by step with Python and BM25.

## What is a search engine?

A search engine takes a **query** (what you type), compares it with a collection of **documents**, and returns the most relevant ones first. Think of a librarian who knows every book on the shelves and hands you the best matches.

## Key terms

| Term | Meaning |
|---|---|
| Document | One unit of text that can be returned, such as a sentence or article |
| Corpus | The whole collection of documents |
| Query | The words the user searches for |
| Token | One piece of text, here a word |
| Tokenization | Splitting text into tokens |
| Ranking | Ordering documents by relevance score |
| Information retrieval | The field that studies how to find relevant information |

## How a search engine works

1. **Collect** documents.
2. **Process** the text: lowercase it and split it into words.
3. **Index** it: record the statistics needed for searching.
4. **Score** each document against the query.
5. **Rank** and show the best results.

## What is BM25?

BM25 (Best Matching 25) is a ranking function. It scores a document using three ideas:

- **Term frequency:** more occurrences of a query word raise the score, with diminishing returns.
- **Inverse document frequency (IDF):** rare words count more than common ones.
- **Document length:** a match in a short document counts more than in a long one.

For each query word, BM25 computes the following and adds the results:

```text
IDF * f * (k1 + 1) / (f + k1 * (1 - b + b * length / average_length))
IDF = ln((N - n + 0.5) / (n + 0.5))
```

- `f`: times the word appears in the document
- `N`: number of documents
- `n`: number of documents containing the word
- `k1` (1.5 by default): how quickly repetition stops helping
- `b` (0.75 by default): how strongly length matters

The `rank-bm25` library replaces negative IDF values (very common words) with a small positive value.

### Worked example: query `school`

- `N = 3`, `n = 1`, so `IDF = ln(2.5 / 1.5) = 0.51`
- `f = 1`, document length = 4, average length = 6
- Score = `0.51 * 2.5 / (1 + 1.5 * (0.25 + 0.75 * 4 / 6)) = 0.60`

## BM25 vs embeddings

BM25 matches **exact words**. Embeddings turn text into numbers that represent **meaning**, so they can match related words. Combining both is called **hybrid search**.

## The code

| Part of `search.py` | Purpose |
|---|---|
| `doc.lower().split()` | Lowercase and tokenize |
| `BM25Okapi(corpus)` | Gather word statistics |
| `bm25.get_scores(query)` | One score per document |
| `zip(scores, documents)` | Pair each score with its text |
| `sorted(..., reverse=True)` | Highest score first |
| `f"{score:.2f}"` | Show two decimal places |

## Run

Requires [uv](https://docs.astral.sh/uv/).

```bash
uv run search.py
```

```text
Search: school
0.60  Students learn at school
```

## Limitations

- Punctuation is not removed, so `school.` does not match `school`.
- Synonyms and meaning are not understood.
- The documents are three sample sentences written in the code.

## Roadmap

- [x] Basic BM25 search
- [ ] Text cleaning
- [ ] Collect 50-100 Tetun articles
- [ ] Web interface with Django
- [ ] Compare BM25 with embeddings