import pytest
from pydantic import ValidationError

from backend.app.schemas.contract import (
    ContractExtraction,
    ExtractedField,
    Evidence,
    ExtractionStatus,
)


def test_valid_contract_extraction():

    contract = ContractExtraction(
        document_id="CONTRACT_001",
        document_name="Supply Agreement",

        parties=[
            ExtractedField(
                value="ABC Technologies Ltd.",
                evidence=[
                    Evidence(
                        text="ABC Technologies Ltd. (the Customer)",
                        page_number=1
                    )
                ],
                confidence=0.98,
                status=ExtractionStatus.FOUND
            )
        ],

        agreement_date=ExtractedField(
            value="15 January 2018",
            evidence=[
                Evidence(
                    text="This Agreement is made on the 15th day of January 2018.",
                    page_number=2
                )
            ],
            confidence=0.99,
            status=ExtractionStatus.FOUND
        ),

        effective_date=ExtractedField(
            value=None,
            evidence=[],
            confidence=None,
            status=ExtractionStatus.NOT_FOUND
        ),

        expiration_date=ExtractedField(
            value="15 January 2028",
            evidence=[
                Evidence(
                    text="This agreement is for a term of ten (10) years.",
                    page_number=2
                )
            ],
            confidence=0.90,
            status=ExtractionStatus.FOUND
        ),

        governing_law=ExtractedField(
            value="Hong Kong",
            evidence=[
                Evidence(
                    text="This Agreement shall be governed by the laws of Hong Kong.",
                    page_number=8
                )
            ],
            confidence=0.95,
            status=ExtractionStatus.FOUND
        )
    )

    assert contract.document_id == "CONTRACT_001"
    assert len(contract.parties) == 1
    assert contract.effective_date.status == ExtractionStatus.NOT_FOUND


def test_invalid_confidence_score():

    with pytest.raises(ValidationError):

        ExtractedField(
            value="Hong Kong",
            evidence=[],
            confidence=1.5,
            status=ExtractionStatus.FOUND
        )


def test_invalid_page_number():

    with pytest.raises(ValidationError):

        Evidence(
            text="Sample contract evidence",
            page_number=0
        )


def test_missing_information():

    field = ExtractedField(
        value=None,
        evidence=[],
        confidence=None,
        status=ExtractionStatus.NOT_FOUND
    )

    assert field.value is None
    assert field.status == ExtractionStatus.NOT_FOUND