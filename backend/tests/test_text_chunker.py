from backend.app.services.text_chunker import chunk_document


def test_document_is_split_into_multiple_chunks():

    pages = [
        {"page_number": 1, "text": "A" * 5000},
        {"page_number": 2, "text": "B" * 5000},
        {"page_number": 3, "text": "C" * 5000},
    ]

    chunks = chunk_document(
        pages,
        chunk_size=10000,
        overlap_pages=1
    )

    assert len(chunks) == 2
    assert chunks[0]["page_numbers"] == [1, 2]
    assert chunks[1]["page_numbers"] == [2, 3]


def test_page_overlap_is_preserved():

    pages = [
        {"page_number": 1, "text": "Page one"},
        {"page_number": 2, "text": "Page two"},
        {"page_number": 3, "text": "Page three"},
    ]

    chunks = chunk_document(
        pages,
        chunk_size=20,
        overlap_pages=1
    )

    assert chunks[0]["page_numbers"] == [1, 2]
    assert chunks[1]["page_numbers"] == [2, 3]


def test_empty_document():

    chunks = chunk_document([])

    assert chunks == []