from typing import Any


def chunk_document(
    pages: list[dict[str, Any]],
    chunk_size: int = 12000,
    overlap_pages: int = 1
) -> list[dict[str, Any]]:
    """
    Split a page-wise extracted document into chunks.

    Args:
        pages: List of pages containing page_number and text.
        chunk_size: Target maximum number of characters per chunk.
        overlap_pages: Number of previous pages to carry forward.

    Returns:
        List of chunks with their source page information.
    """

    if chunk_size <= 0:
        raise ValueError("chunk_size must be greater than zero")

    if overlap_pages < 0:
        raise ValueError("overlap_pages cannot be negative")

    chunks = []
    current_pages = []
    current_length = 0

    def create_chunk(page_group):
        return {
            "chunk_id": f"CHUNK_{len(chunks) + 1:03d}",
            "start_page": page_group[0]["page_number"],
            "end_page": page_group[-1]["page_number"],
            "text": "\n\n".join(
                page["text"] for page in page_group
            ),
            "page_numbers": [
                page["page_number"] for page in page_group
            ]
        }

    for page in pages:

        page_text = page.get("text", "")
        page_number = page["page_number"]

        page_data = {
            "page_number": page_number,
            "text": page_text
        }

        if current_pages and current_length + len(page_text) > chunk_size:

            chunks.append(create_chunk(current_pages))

            # Retain the last N pages for contextual overlap.
            current_pages = (
                current_pages[-overlap_pages:]
                if overlap_pages > 0
                else []
            )

            current_length = sum(
                len(p["text"]) for p in current_pages
            )

        current_pages.append(page_data)
        current_length += len(page_text)

        # A single page can exceed chunk_size.
        # We keep that page intact for now.

    if current_pages:
        chunks.append(create_chunk(current_pages))

    return chunks