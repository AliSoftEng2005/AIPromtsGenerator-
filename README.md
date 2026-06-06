# AI Answer Evaluation Tool

## Overview

This is a lightweight local CLI tool built in Python to evaluate AI assistant answers against reference answers.

The tool applies deterministic scoring rules and generates:

* Per-item evaluation scores
* Short scoring reasons
* Overall evaluation summary

The solution is fully local and does not use external LLM APIs.

---

# Features

* Reads evaluation items from a JSON file
* Normalizes text using lowercase conversion and whitespace trimming
* Gives:

  * `1.0` for exact matches
  * Partial scores using token overlap
  * `0.0` for missing answers
* Returns structured JSON output
* Handles common edge cases cleanly

---

# Project Structure

```text
project/
│
├── main.py
├── sample_input.json
├── README.md
└── .gitignore
```

---

# Requirements

* Python 3.10+
* No external dependencies required

---

# How to Run

## 1. Open terminal in the project folder

## 2. Run the program

```bash
python main.py sample_input.json
```

---

# Sample Input Format

```json
[
  {
    "id": "1",
    "prompt": "What is 2 + 2?",
    "reference_answer": "4",
    "model_answer": "The answer is 4."
  }
]
```

---

# Sample Output

```json
{
  "results": [
    {
      "id": "1",
      "score": 1.0,
      "reason": "Full token overlap match."
    }
  ],
  "summary": {
    "average_score": 1.0,
    "number_of_items": 1,
    "number_of_exact_matches": 1,
    "number_of_failed_items": 0
  }
}
```

---

# Scoring Rules

## Exact Match

* Text is normalized by:

  * lowercasing
  * trimming whitespace
* Exact normalized matches receive:

  * `score = 1.0`

## Partial Match

* Token overlap similarity is used
* Score is calculated as:

```text
overlapping_tokens / reference_tokens
```

## Failed Match

* If either answer is missing:

  * `score = 0.0`

---

# Edge Cases Handled

* Missing answers
* Invalid JSON files
* Empty token sets
* Missing input file
* Non-list JSON input

---

# Manual Testing

## Test 1 — Exact Match

Reference:

```text
approved
```

Model:

```text
Approved
```

Expected:

```text
score = 1.0
```

---

## Test 2 — No Match

Reference:

```text
red
```

Model:

```text
blue
```

Expected:

```text
score = 0.0
```

---

# Tradeoffs

This implementation uses simple deterministic token overlap scoring instead of semantic similarity.

Advantages:

* Fast
* Explainable
* Fully local
* No external dependencies

Limitations:

* Does not understand synonyms
* Does not evaluate meaning/context deeply
* Token overlap may over-score some responses

---

# Possible Improvements

* Add semantic similarity methods
* Add synonym matching
* Add unit tests using pytest
* Convert into a FastAPI service
* Add configurable scoring strategies
* Add CSV support
