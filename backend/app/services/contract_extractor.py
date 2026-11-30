import json

from backend.app.schemas.contract import ContractExtraction
from backend.app.services.llm_client import llm_client


SYSTEM_PROMPT = """
You are ClauseIQ, an expert commercial contract analysis engine.

Your task is to extract structured information from contracts.

RULES:
1. Only extract information explicitly supported by the contract.
2. Never invent, assume, or infer missing contractual details.
3. Evidence must be an exact quote from the contract.
4. Evidence must include the correct page number.
5. If information cannot be found, set value to null,
   evidence to an empty list, confidence to null,
   and status to "not_found".
6. If information is ambiguous, set status to "needs_review".
7. Confidence must be a number between 0 and 1.
8. Return ONLY valid JSON. Do not include markdown.

For every field, use this structure:

{
    "value": "extracted information or null",
    "evidence": [
        {
            "text": "exact text from the contract",
            "page_number": 1
        }
    ],
    "confidence": 0.95,
    "status": "found"
}

Extract these fields:

- contract_type
- parties
- agreement_date
- effective_date
- expiration_date
- payment_terms
- renewal_terms
- termination_terms
- governing_law
- liability_terms
- confidentiality_terms
- dispute_resolution
- obligations
"""


class ContractExtractor:

    def extract(
        self,
        document_id: str,
        document_name: str,
        pages: list[dict]
    ) -> ContractExtraction:

        contract_text = "\n\n".join(
            f"[PAGE {page['page_number']}]\n{page['text']}"
            for page in pages
        )

        user_prompt = f"""
Analyze the following contract.

DOCUMENT ID: {document_id}
DOCUMENT NAME: {document_name}

CONTRACT TEXT:

{contract_text}
"""

        response = llm_client.generate_response(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0
        )

        data = json.loads(response)

        data["document_id"] = document_id
        data["document_name"] = document_name

        return ContractExtraction.model_validate(data)


contract_extractor = ContractExtractor()