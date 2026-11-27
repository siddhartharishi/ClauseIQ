import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from backend.app.services.text_chunker import chunk_document


INPUT_FILE = Path(
    "data/processed/extracted/"
    "UpjohnInc_20200121_10-12G_EX-2.6_11948692_EX-2.6_Manufacturing Agreement_ Supply Agreement.json"
)

OUTPUT_FILE = Path("data/processed/upjohn_chunks.json")


def main():
    with open(INPUT_FILE, encoding="utf-8") as file:
        document = json.load(file)

    chunks = chunk_document(
        pages=document["pages"],
        chunk_size=12000,
        overlap_pages=1
    )

    print("Document:", document["filename"])
    print("Total pages:", document["total_pages"])
    print("Total chunks:", len(chunks))

    for chunk in chunks:
        print(
            f"{chunk['chunk_id']}: "
            f"Pages {chunk['start_page']}-{chunk['end_page']} | "
            f"{len(chunk['text'])} characters"
        )

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(chunks, file, indent=4, ensure_ascii=False)

    print("\nChunks saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    main()