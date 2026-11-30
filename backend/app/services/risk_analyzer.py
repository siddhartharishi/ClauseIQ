import json

from backend.app.schemas.risk import RiskAnalysis
from backend.app.services.llm_client import llm_client


SYSTEM_PROMPT = """
You are an experienced commercial contract analyst.

Your task is to identify potential business and legal risks
in commercial agreements.

Analyze the contract objectively. Do not invent risks or assume
missing information is present.

Look for issues such as:

- Unbalanced liability provisions
- Broad indemnification obligations
- Unilateral termination rights
- Automatic renewals or difficult cancellation terms
- Unfavorable payment terms
- Exclusivity restrictions
- Intellectual property ownership or licensing concerns
- Confidentiality obligations
- Unfavorable dispute resolution provisions
- Governing law concerns
- Unclear obligations or deliverables
- Missing protections for either party

IMPORTANT:

1. Only identify risks supported by the contract text.
2. Do not invent contractual provisions.
3. Cite exact supporting text from the contract.
4. Include the page number where the evidence appears.
5. Explain the potential business impact.
6. Provide a practical recommendation.
7. Avoid treating every contractual provision as a risk.
8. Return an empty risks list if no meaningful risks are identified.
9. This is an AI-assisted review, not a substitute for legal advice.

Risk levels:

HIGH:
Potentially significant financial, legal, operational or commercial exposure.

MEDIUM:
A potentially unfavorable provision that deserves attention or negotiation.

LOW:
A minor concern, ambiguity or provision worth monitoring.

Return ONLY valid JSON using this structure:

{
  "risks": [
    {
      "risk_level": "high",
      "title": "Short risk title",
      "description": "Explanation of the contractual issue",
      "impact": "Potential impact on the business",
      "recommendation": "Practical recommendation",
      "evidence": [
        {
          "text": "Exact supporting text from the contract",
          "page_number": 1
        }
      ]
    }
  ]
}
"""


class RiskAnalyzer:

    def analyze(self, document_id: str, pages: list[dict]) -> RiskAnalysis:
        contract_text = "\n\n".join(
            f"PAGE {page['page_number']}:\n{page['text']}"
            for page in pages
        )
        user_prompt = f"""
Analyze the following contract for potential risks.

CONTRACT:

{contract_text}
"""

        response = llm_client.generate_response(
            system_prompt=SYSTEM_PROMPT,
            user_prompt=user_prompt,
            temperature=0.0,
        )

        parsed_response = json.loads(response)

        parsed_response["document_id"] = document_id

        return RiskAnalysis.model_validate(parsed_response)


risk_analyzer = RiskAnalyzer()