import sys
import json
import re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

GROUND_TRUTH_DIR = Path("data/ground_truth/extraction_labels")
EXTRACTED_DIR = Path("data/processed/extracted")
REPORT_DIR = Path("data/ground_truth/evaluation_results")


def normalize_text(text: str) -> str:
    """Normalize text for formatting-independent comparison."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9]", "", text)
    return text


def validate_contract(ground_truth_path: Path) -> dict:

    with open(ground_truth_path, encoding="utf-8") as file:
        ground_truth = json.load(file)

    filename = Path(ground_truth["filename"]).stem
    extracted_path = EXTRACTED_DIR / f"{filename}.json"

    if not extracted_path.exists():
        raise FileNotFoundError(
            f"Extracted document not found: {extracted_path}"
        )

    with open(extracted_path, encoding="utf-8") as file:
        extracted_document = json.load(file)

    full_text = "\n".join(
        page["text"] for page in extracted_document["pages"]
    )

    normalized_document = normalize_text(full_text)

    total_answers = 0
    matched_answers = 0
    missing_answers = []
    manual_review_answers = []

    for annotation in ground_truth["annotations"]:

        for answer in annotation["answers"]:

            expected_text = answer["text"]
            normalized_answer = normalize_text(expected_text)

            total_answers += 1

            if not normalized_answer:
                manual_review_answers.append({
                    "category": annotation["category"],
                    "expected_text": expected_text
                })

            elif normalized_answer in normalized_document:
                matched_answers += 1

            else:
                missing_answers.append({
                    "category": annotation["category"],
                    "expected_text": expected_text
                })

    match_percentage = (
        matched_answers / total_answers * 100
        if total_answers else 0
    )

    return {
        "document_id": ground_truth["document_id"],
        "contract_title": ground_truth["contract_title"],
        "total_answers": total_answers,
        "matched_answers": matched_answers,
        "missing_count": len(missing_answers),
        "match_percentage": round(match_percentage, 2),
        "missing_answers": missing_answers,
        "manual_review_count": len(manual_review_answers),
        "manual_review_answers": manual_review_answers,
    }


def main():

    REPORT_DIR.mkdir(parents=True, exist_ok=True)

    ground_truth_files = sorted(
        GROUND_TRUTH_DIR.glob("contract_*.json")
    )

    if not ground_truth_files:
        print("No ground-truth files found.")
        return

    results = []

    print(f"Found {len(ground_truth_files)} ground-truth files.\n")

    for index, ground_truth_path in enumerate(
        ground_truth_files, start=1
    ):

        print(f"[{index}/{len(ground_truth_files)}] Validating...")

        try:
            result = validate_contract(ground_truth_path)
            results.append(result)

            print(f"Contract: {result['document_id']}")
            print(f"Matched: {result['matched_answers']}/{result['total_answers']}")
            print(f"Missing: {result['missing_count']}")
            print(f"Match: {result['match_percentage']}%\n")

        except Exception as error:
            print(f"ERROR: {error}\n")

    total_answers = sum(r["total_answers"] for r in results)
    total_matched = sum(r["matched_answers"] for r in results)
    total_missing = sum(r["missing_count"] for r in results)
    total_manual_review = sum(r["manual_review_count"] for r in results)

    overall_percentage = (
        total_matched / total_answers * 100
        if total_answers else 0
    )

    verified_percentage = (
        total_matched / total_answers * 100
        if total_answers else 0
    )

    report = {
        "contracts_validated": len(results),
        "total_expected_answers": total_answers,
        "total_matched_answers": total_matched,
        "total_missing_answers": total_missing,
        "overall_match_percentage": round(overall_percentage, 2),
        "contract_results": results
    }

    report_path = REPORT_DIR / "extraction_validation_report.json"

    with open(report_path, "w", encoding="utf-8") as file:
        json.dump(report, file, indent=4, ensure_ascii=False)

    print("\n========== OVERALL VALIDATION ==========")
    print("Contracts validated:", len(results))
    print("Total expected answers:", total_answers)
    print("Matched answers:", total_matched)
    print("Missing answers:", total_missing)
    print("Manual review required:", total_manual_review)
    print(f"Verified match percentage: {verified_percentage:.2f}%")
    print(f"Overall match percentage: {overall_percentage:.2f}%")
    print("\nReport saved to:", report_path)


if __name__ == "__main__":
    main()