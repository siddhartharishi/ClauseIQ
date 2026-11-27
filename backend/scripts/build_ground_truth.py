import json
import re
import hashlib
from pathlib import Path

PDF_DIR = Path("data/raw/cuad/selected")

JSON_PATH = Path(
    "data/raw/cuad/extracted/CUADv1.json"
)

OUTPUT_DIR = Path(
    "data/ground_truth/extraction_labels"
)


def normalize(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


def extract_annotations(contract):
    annotations = []

    for paragraph_index, paragraph in enumerate(
        contract["paragraphs"]
    ):
        context = paragraph["context"]

        for qa in paragraph["qas"]:

            category = qa["id"].split("__")[-1]

            answers = []

            for answer in qa.get("answers", []):

                text = answer["text"]
                start = answer["answer_start"]
                end = start + len(text)

                # Verify that the annotation matches
                # the original contract text.
                valid = context[start:end] == text

                answers.append({
                    "text": text,
                    "start": start,
                    "end": end,
                    "span_valid": valid
                })

            annotations.append({
                "category": category,
                "question": qa["question"],
                "paragraph_index": paragraph_index,
                "is_present": len(answers) > 0,
                "answers": answers
            })

    return annotations


def main():

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with open(JSON_PATH, encoding="utf-8") as f:
        dataset = json.load(f)

    contracts = dataset["data"]

    selected_pdfs = sorted(PDF_DIR.glob("*.pdf"))

    results = []

    for index, pdf in enumerate(selected_pdfs, start=1):

        filename = normalize(pdf.stem)

        matches = [
            contract for contract in contracts
            if normalize(contract["title"]) == filename
        ]

        if len(matches) != 1:
            raise ValueError(
                f"Expected one match for {pdf.name}, "
                f"found {len(matches)}"
            )

        contract = matches[0]

        annotations = extract_annotations(contract)

        invalid_spans = [
            answer
            for annotation in annotations
            for answer in annotation["answers"]
            if not answer["span_valid"]
        ]

        record = {
            "document_id": f"CONTRACT_{index:03d}",
            "filename": pdf.name,
            "contract_title": contract["title"],
            "source_json": str(JSON_PATH),
            "annotation_source": "CUAD",
            "annotation_count": len(annotations),
            "annotations": annotations,
            "validation": {
                "total_answers": sum(
                    len(a["answers"]) for a in annotations
                ),
                "invalid_spans": len(invalid_spans)
            }
        }

        output_file = (
            OUTPUT_DIR / f"contract_{index:03d}.json"
        )

        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(record, f, indent=4, ensure_ascii=False)

        results.append(record)

        print(f"\nGenerated: {output_file}")
        print(f"Contract: {contract['title']}")
        print(f"Annotations: {len(annotations)}")
        print(f"Invalid spans: {len(invalid_spans)}")

    print("\n========== SUMMARY ==========")
    print("Contracts processed:", len(results))
    print(
        "Total annotations:",
        sum(r["annotation_count"] for r in results)
    )
    print(
        "Total invalid spans:",
        sum(r["validation"]["invalid_spans"] for r in results)
    )
    print("Output directory:", OUTPUT_DIR)


if __name__ == "__main__":
    main()