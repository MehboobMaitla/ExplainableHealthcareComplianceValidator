# Real-Time HIPAA + CFR Part 2 Compliance Validator

A research prototype that validates healthcare data exchanges against HIPAA and CFR Part 2 regulations using semantic reasoning, explainability, and blockchain logging.

## 🎯 Overview

This system simulates healthcare data exchange and validates compliance in real-time using:
- **Knowledge Graph (RDF/OWL)**: Encodes compliance rules
- **Semantic Reasoning (SPARQL)**: Detects violations automatically
- **Explainability Engine**: Generates human-readable explanations
- **Blockchain Logging**: Records results on local Ethereum (Ganache)
- **Interactive Dashboard**: Streamlit UI for monitoring

## 🚀 Quick Start

### Prerequisites
- Python 3.10+
- pip

### Installation
```bash
cd ExplainableHealthcareComplianceValidator
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Run Demo
```bash
python3 main.py
```
Processes 10 sample claims, validates compliance, generates explanations, and logs results.

### Launch Dashboard
```bash
streamlit run app/dashboard.py
```
Interactive web app at `http://localhost:8501` for real-time monitoring and validation.

## ✨ Features

- **Knowledge Graph**: RDF-based ontology with HIPAA/CFR Part 2 rules
- **Semantic Reasoning**: SPARQL queries for automated violation detection
- **Explainability**: Human-readable violation explanations with regulatory citations
- **Blockchain Logging**: Immutable audit trail with transaction hashing
- **Dashboard**: Interactive UI for claim validation and audit reports

## 📁 Project Structure

```
ExplainableHealthcareComplianceValidator/
├── kg/                    # Knowledge Graph (RDF ontology)
├── reasoner/              # Semantic engine & explainability
├── blockchain/            # Web3 integration & logging
├── app/                   # Streamlit dashboard
├── data/                  # Sample data & generated reports
├── main.py               # Entry point
├── requirements.txt      # Dependencies
└── README.md            # This file
```

## 💻 Usage

### Command Line
```bash
python3 main.py  # Full demo workflow
```

### Python API
```python
from kg.ontology import get_ontology_graph
from reasoner.semantic_engine import ComplianceValidator

ontology = get_ontology_graph()
validator = ComplianceValidator(ontology)

result = validator.engine.validate_compliance(
    patient_id="P_001",
    data_type="substance_abuse",
    has_consent=False,
    sender_org="Hospital",
    receiver_org="Insurance"
)
print(result)  # {'is_compliant': False, 'violations': [...]}
```

### Dashboard
- **Dashboard**: Overview metrics
- **Validate Claims**: Single/batch validation
- **Blockchain Log**: Transaction viewer
- **Batch Analysis**: Audit reports

## 🔐 Compliance Rules

| Rule | Severity | Trigger |
|------|----------|---------|
| CFR Part 2 §2.13 | CRITICAL | Substance abuse data without consent |
| HIPAA §164.504 | HIGH | Mental health data without consent |
| HIPAA §164.521 | CRITICAL | HIV/AIDS status without consent |
| HIPAA §164.502 | MEDIUM | External PHI transfer without consent |

## 📊 Sample Output

```
Validation complete
- Total transfers: 10
- Compliant: 5 (50%)
- Non-compliant: 5 (50%)
- Violations: 5 (2 CRITICAL, 2 HIGH, 1 MEDIUM)
```

## 🛠️ Advanced

- **Blockchain**: Optional Ganache integration for full Ethereum logging
- **Custom Rules**: Extend ontology and engine for new regulations
- **API Docs**: See code comments and `ARCHITECTURE.md`
- **Troubleshooting**: Check `QUICKSTART.md`

## 📚 References

- [HIPAA Privacy Rule](https://www.hhs.gov/hipaa/for-professionals/privacy/index.html)
- [42 CFR Part 2](https://www.ecfr.gov/current/title-42/part-2)
- [RDFLib](https://rdflib.readthedocs.io/)
- [Streamlit](https://docs.streamlit.io/)

## 📄 Additional Docs

- `QUICKSTART.md`: Quick reference guide
- `ARCHITECTURE.md`: Technical design details

---

**Version:** 1.0.0 | **Status:** Production-Ready Prototype | **License:** Research Use