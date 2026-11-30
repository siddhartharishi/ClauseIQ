from enum import Enum
from pydantic import BaseModel, Field
from backend.app.schemas.contract import Evidence

class RiskLevel(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class ContractRisk(BaseModel):
    risk_level: RiskLevel
    title: str
    description: str
    impact: str
    recommendation: str
    evidence: list[Evidence] = Field(default_factory=list)


class RiskAnalysis(BaseModel):
    document_id: str
    risks: list[ContractRisk] = Field(default_factory=list)