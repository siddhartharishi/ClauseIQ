import json
import re
from pathlib import Path

PDF_DIR = Path("data/raw/cuad/selected")

JSON_PATH = Path(
    "data/raw/cuad/extracted/CUADv1.json"
)


def normalize(text):
    return re.sub(r"[^a-z0-9]", "", text.lower())


with open(JSON_PATH, encoding="utf-8") as f:
    dataset = json.load(f)

contracts = dataset["data"]

selected_pdfs = list(PDF_DIR.glob("*.pdf"))

for pdf in selected_pdfs:

    filename = normalize(pdf.stem)

    # Match using company name / filename prefix
    matches = [
        contract
        for contract in contracts
        if normalize(contract["title"]) in filename
        or filename in normalize(contract["title"])
    ]

    print("\nPDF:", pdf.name)

    if len(matches) == 1:
        contract = matches[0]

        print("MATCH:", contract["title"])

        questions = contract["paragraphs"][0]["qas"]

        print("Available annotations:", len(questions))

    elif len(matches) == 0:
        print("NO MATCH FOUND")

    else:
        print("MULTIPLE MATCHES:")
        for match in matches:
            print("-", match["title"])