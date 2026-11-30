from enum import Enum
from typing import Optional

from pydantic import BaseModel, Field


class ExtractionStatus(str, Enum):
    FOUND = "found"
    NOT_FOUND = "not_found"
    NEEDS_REVIEW = "needs_review"


class Evidence(BaseModel):
    text: str = Field(
        description="Exact supporting text from the contract"
    )

    page_number: int = Field(
        ge=1,
        description="Page number where the evidence appears"
    )


class ExtractedField(BaseModel):
    value: Optional[str] = Field(
        default=None,
        description="Extracted contractual information"
    )

    evidence: list[Evidence] = Field(
        default_factory=list,
        description="Supporting evidence from the document"
    )

    confidence: Optional[float] = Field(
        default=None,
        ge=0.0,
        le=1.0,
        description="Model confidence score between 0 and 1"
    )

    status: ExtractionStatus


class ContractExtraction(BaseModel):
    document_id: str
    document_name: str

    contract_type: ExtractedField
    parties: ExtractedField
    agreement_date: ExtractedField
    effective_date: ExtractedField
    expiration_date: ExtractedField
    payment_terms: ExtractedField
    renewal_terms: ExtractedField
    termination_terms: ExtractedField
    governing_law: ExtractedField
    liability_terms: ExtractedField
    confidentiality_terms: ExtractedField
    dispute_resolution: ExtractedField
    obligations: ExtractedField