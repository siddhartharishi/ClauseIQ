# ClauseIQ — Contract Extraction Schema

**Version:** 1.0  
**Status:** Initial specification

## 1. Purpose

Define a standardized structure for extracting contractual information from uploaded PDF agreements.

The schema will serve as the common data contract between the extraction engine, backend, database, and frontend.

## 2. Extraction principles

- Every contract must follow the same schema.
- Extracted information must be supported by evidence from the original document.
- Multiple values must be supported for fields such as parties and licenses.
- Missing information must be represented explicitly.
- The system must not invent or infer contractual terms that are not supported by the document.
- Each extracted value should have a confidence score.

## 3. Output structure

Every processed contract should produce the following structure:

```json
{
  "document_id": "CONTRACT_001",
  "document_name": "Supply Agreement",
  "processing_status": "completed",
  "extracted_fields": {
    "parties": {
      "is_present": true,
      "values": [
        {
          "value": "ABC Technologies Ltd.",
          "evidence": "ABC Technologies Ltd., hereinafter referred to as the Customer.",
          "page_number": 1,
          "confidence": 0.98
        }
      ]
    }
  }
}
```

### Field definitions

| Property | Description |
|---|---|
| `document_id` | Unique identifier for the uploaded contract |
| `document_name` | Name of the contract |
| `processing_status` | Processing state |
| `extracted_fields` | Structured contractual information |
| `is_present` | Whether the information was found |
| `values` | One or more extracted values |
| `value` | Extracted information |
| `evidence` | Supporting text from the contract |
| `page_number` | Page where the evidence was found |
| `confidence` | Model confidence score between 0 and 1 |

## 4. Initial extraction categories

The initial version will support the 41 categories provided by the CUAD dataset.

### A. Contract identification

- Document Name
- Parties
- Agreement Date
- Effective Date
- Expiration Date

### B. Contract duration and termination

- Renewal Term
- Notice Period To Terminate Renewal
- Termination For Convenience
- Post-Termination Services

### C. Legal and jurisdictional terms

- Governing Law
- Third Party Beneficiary
- Covenant Not To Sue

### D. Restrictions and obligations

- Non-Compete
- Exclusivity
- No-Solicit Of Customers
- Competitive Restriction Exception
- No-Solicit Of Employees
- Non-Disparagement
- Most Favored Nation

### E. Commercial terms

- Revenue/Profit Sharing
- Price Restrictions
- Minimum Commitment
- Volume Restriction

### F. Intellectual property and licensing

- Ip Ownership Assignment
- Joint Ip Ownership
- License Grant
- Non-Transferable License
- Affiliate License-Licensor
- Affiliate License-Licensee
- Unlimited/All-You-Can-Eat-License
- Irrevocable Or Perpetual License
- Source Code Escrow

### G. Contract changes and rights

- Rofr/Rofo/Rofn
- Change Of Control
- Anti-Assignment
- Audit Rights

### H. Liability and risk

- Uncapped Liability
- Cap On Liability
- Liquidated Damages
- Warranty Duration
- Insurance

## 5. Future extraction categories

The following fields are important for vendor contract intelligence but are not part of the initial 41 CUAD categories.

We will introduce them in a later iteration:

- Payment Terms
- Payment Due Dates
- Late Payment Penalties
- Deliverables
- Service-Level Agreements
- Confidentiality Obligations
- Indemnification Obligations
- Data Protection Obligations
- Dispute Resolution
- Force Majeure

These will require additional evaluation data.

## 6. Missing information and extraction failures

We must distinguish between:

- `is_present: false` — the information was not found in the contract.
- Processing failure — the system could not reliably process or extract the information.

An absent field should not be treated as an extraction error.

## 7. Ground-truth evaluation

CUAD annotations will serve as the initial reference dataset.

ClauseIQ's extracted results will be evaluated against the annotated answers using:

- Exact match
- Precision
- Recall
- F1 score

Evaluation will initially focus on the 41 CUAD categories.

## 8. Future considerations

The schema may evolve to support:

- Contract comparison
- Risk identification
- Renewal and expiry monitoring
- Obligation tracking
- Multi-document intelligence
- Human review and correction