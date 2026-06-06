import json
import re
import argparse
from typing import List, Dict, Any


def normalize_text(text: str) -> str:
    """
    Normalize text by trimming whitespace and converting to lowercase.
    """
    return text.strip().lower()


def tokenize(text: str) -> set:
    """
    Convert text into a set of lowercase word tokens.
    """
    text = normalize_text(text)
    return set(re.findall(r"\b\w+\b", text))


def score_answer(reference: str, model: str) -> tuple[float, str]:
    """
    Score a model answer against a reference answer.

    Rules:
    - 1.0 for exact match after normalization
    - Partial score using token overlap
    - 0.0 if answers are missing
    """

    if not reference or not model:
        return 0.0, "Missing reference answer or model answer."

    ref_norm = normalize_text(reference)
    model_norm = normalize_text(model)

    # Exact match
    if ref_norm == model_norm:
        return 1.0, "Exact match after normalization."

    # Token overlap scoring
    ref_tokens = tokenize(reference)
    model_tokens = tokenize(model)

    if not ref_tokens or not model_tokens:
        return 0.0, "No valid tokens to compare."

    overlap = ref_tokens.intersection(model_tokens)

    score = len(overlap) / len(ref_tokens)

    if score == 0:
        return 0.0, "No token overlap."

    if score == 1.0:
        return 1.0, "Full token overlap match."

    return round(score, 2), "Partial match based on token overlap."


def evaluate_items(items: List[Dict[str, Any]]) -> Dict[str, Any]:
    """
    Evaluate all items and generate summary statistics.
    """

    results = []

    exact_matches = 0
    failed_items = 0
    total_score = 0.0

    for item in items:
        item_id = item.get("id", "unknown")
        reference = item.get("reference_answer")
        model = item.get("model_answer")

        score, reason = score_answer(reference, model)

        if score == 1.0:
            exact_matches += 1

        if score == 0.0:
            failed_items += 1

        total_score += score

        results.append({
            "id": item_id,
            "score": score,
            "reason": reason
        })

    item_count = len(items)

    average_score = (
        round(total_score / item_count, 2)
        if item_count > 0
        else 0.0
    )

    return {
        "results": results,
        "summary": {
            "average_score": average_score,
            "number_of_items": item_count,
            "number_of_exact_matches": exact_matches,
            "number_of_failed_items": failed_items
        }
    }


def main():
    parser = argparse.ArgumentParser(
        description="Evaluate AI assistant answers locally."
    )

    parser.add_argument(
        "file",
        help="Path to the JSON input file"
    )

    args = parser.parse_args()

    try:
        with open(args.file, "r", encoding="utf-8") as file:
            items = json.load(file)

        if not isinstance(items, list):
            raise ValueError(
                "Input JSON must contain a list of evaluation items."
            )

        output = evaluate_items(items)

        print(json.dumps(output, indent=2))

    except FileNotFoundError:
        print(json.dumps({
            "error": "Input file not found."
        }, indent=2))

    except json.JSONDecodeError:
        print(json.dumps({
            "error": "Invalid JSON format."
        }, indent=2))

    except Exception as error:
        print(json.dumps({
            "error": str(error)
        }, indent=2))


if __name__ == "__main__":
    main()