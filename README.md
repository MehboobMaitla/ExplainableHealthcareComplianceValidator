# Real-Time HIPAA + CFR Part 2 Compliance Validator with Explainable Alerts

A sophisticated research prototype that validates healthcare data exchanges against HIPAA and CFR Part 2 regulations using semantic reasoning, explainability, and blockchain logging.

## 🎯 Overview

This system simulates a healthcare data exchange network and validates compliance in real-time using:

- **Knowledge Graph (RDF/OWL)**: Encodes healthcare compliance rules
- **Semantic Reasoning (SPARQL)**: Detects violations automatically
- **Explainability Engine**: Converts violations to human-readable explanations
- **Blockchain Logging**: Records all results on local Ethereum (Ganache)
- **Interactive Dashboard**: Streamlit UI for monitoring and analysis

## 📋 Table of Contents

- [Features](#features)
- [Quick Start](#quick-start)
- [System Architecture](#system-architecture)
- [Regulatory Framework](#regulatory-framework)
- [Project Structure](#project-structure)
- [Usage](#usage)
- [Compliance Rules](#compliance-rules)
- [API Documentation](#api-documentation)
- [Blockchain Integration](#blockchain-integration)
- [Advanced Configuration](#advanced-configuration)
- [Troubleshooting](#troubleshooting)

---

## ✨ Features

### 1. **Knowledge Graph & Semantic Reasoning**
- RDF-based ontology for healthcare entities (Patient, DataType, Organization, Consent)
- Encoded compliance rules for HIPAA and CFR Part 2
- SPARQL query engine for automated violation detection
- Extensible rules framework for adding new regulations

### 2. **Explainability**
- Human-readable violation explanations
- Regulatory citations and references
- Remediation guidance for each violation
- JSON and text-based explanation formats
- Severity levels (CRITICAL/HIGH/MEDIUM/LOW)

### 3. **Blockchain Logging**
- Immutable audit trail of all validations
- Ganache local Ethereum integration
- Transaction hashing and record storage
- Audit report generation
- Export capabilities

### 4. **Interactive Dashboard**
- Real-time compliance monitoring
- Batch validation interface
- Blockchain transaction viewer
- Audit report visualization
- Data export functionality

---

## 🚀 Quick Start

### Prerequisites

- Python 3.10 or higher
- pip (Python package manager)
- Optional: Ganache for full blockchain functionality
- Optional: Node.js for smart contract deployment

### Installation

1. **Clone or download the project:**
```bash
cd ExplainableHealthcareComplianceValidator
```

2. **Create a virtual environment:**
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

### Running the Demonstration

#### Option 1: Command-Line Demo

```bash
python main.py
```

This runs a complete workflow:
1. Loads the healthcare ontology
2. Processes sample claims data
3. Validates compliance
4. Generates explanations
5. Logs results
6. Produces audit reports

**Expected Output:**
```
================================================================================
🏥 HEALTHCARE COMPLIANCE VALIDATOR - PROTOTYPE DEMONSTRATION
================================================================================

[1/5] Initializing components...
  ✓ Knowledge graph loaded
  ✓ Validator, Explainer, and Blockchain Logger initialized

[2/5] Loading sample claims data...
  ✓ Loaded 10 claims

[3/5] Running batch compliance validation...
  ✓ Validation complete
    - Total transfers: 10
    - Compliant: 5
    - Non-compliant: 5
    - Violations found: 7
    - Compliance rate: 50.0%

...
```

#### Option 2: Interactive Dashboard

```bash
streamlit run app/dashboard.py
```

This launches an interactive web dashboard at `http://localhost:8501` with:
- Real-time compliance monitoring
- Claim validation interface
- Blockchain explorer
- Audit reports

---

## 🏗️ System Architecture

### High-Level Flow

```
┌─────────────────┐
│  Sample Claims  │
│    (JSON)       │
└────────┬────────┘
         │
         ▼
┌─────────────────┐      ┌──────────────────┐
│  Compliance     │      │  Knowledge Graph │
│  Validator      │──────│  (RDF/OWL)       │
│  (SPARQL)       │      │  + Rules         │
└────────┬────────┘      └──────────────────┘
         │
         ▼
┌─────────────────┐
│  Violations?    │
└────────┬────────┘
         │
         ├─── YES ───────┐
         │                │
         ▼                ▼
    ┌─────────────────────────────┐
    │  Explainability Engine      │
    │  (Human-Readable Messages)  │
    └────────┬────────────────────┘
             │
             ▼
    ┌─────────────────────────────┐
    │  Blockchain Logger          │
    │  (Ganache/Ethereum)         │
    └────────┬────────────────────┘
             │
             ▼
    ┌─────────────────────────────┐
    │  Dashboard & Reports        │
    │  (Streamlit UI)             │
    └─────────────────────────────┘
```

### Component Details

#### 1. **Knowledge Graph Module** (`/kg`)
- `ontology.py`: RDF ontology definition with HIPAA/CFR Part 2 rules

**Key Classes:**
- Resource definitions (Patient, Organization, DataType, etc.)
- Compliance rules encoded as RDF triples
- SPARQL query templates

**Classes:**
```python
# Define ontology and compliance rules
ontology_graph = get_ontology_graph()
save_ontology("compliance_ontology.ttl")
```

#### 2. **Semantic Reasoning Engine** (`/reasoner`)

**Files:**
- `semantic_engine.py`: SPARQL queries and compliance validation logic
- `explainer.py`: Violation explanation generation

**Key Classes:**
```python
class SemanticReasoningEngine:
    def validate_compliance(patient_id, data_type, has_consent, 
                           sender_org, receiver_org) -> Dict
    
class ComplianceValidator:
    def validate_batch(transfers) -> Dict
    
class ExplanabilityEngine:
    def explain_compliance_result(result) -> str
    def explain_batch_results(batch_result) -> str
```

#### 3. **Blockchain Module** (`/blockchain`)

**Files:**
- `blockchain_logger.py`: Web3.py integration for Ganache

**Key Classes:**
```python
class BlockchainLogger:
    def log_compliance_result(validation_result) -> Dict
    def create_compliance_record(validation_result) -> Dict
    def generate_audit_report() -> Dict
```

#### 4. **Dashboard Application** (`/app`)

**Files:**
- `dashboard.py`: Streamlit multi-page interactive UI

**Features:**
- Dashboard overview
- Single and batch claim validation
- Blockchain transaction viewer
- Audit report generation

---

## 📚 Regulatory Framework

### HIPAA (Health Insurance Portability and Accountability Act)

**Regulation:** 45 CFR Part 164

**Key Rules Implemented:**

1. **Privacy Rule (§164.502)** - Authorization Requirement
   - All PHI requires explicit authorization for secondary use
   - Applies to all healthcare data types
   - Status: ✅ Implemented

2. **Psychotherapy Notes (§164.504(g))** - Mental Health Protection
   - Mental health records require separate specific authorization
   - Cannot be used for treatment or payment without consent
   - Status: ✅ Implemented

3. **HIV/AIDS Status (§164.521)** - Sensitive Category
   - HIV/AIDS information requires explicit authorization
   - Higher protection than general PHI
   - Status: ✅ Implemented

### CFR Part 2 (Federal Confidentiality Rules for Substance Abuse)

**Regulation:** 42 CFR Part 2

**Key Rules Implemented:**

1. **Federal Confidentiality Rule (§2.1)**
   - All substance abuse treatment records are federally protected
   - More stringent than HIPAA
   - Status: ✅ Implemented

2. **Disclosure with Consent (§2.13)**
   - Records cannot be disclosed without affirmative written consent
   - Consent must be specific to the disclosure
   - Status: ✅ Implemented (PRIMARY RULE)

3. **Minimum Necessary (§2.32)**
   - Disclose only information needed for the stated purpose
   - Status: 📋 Documented (requires purpose context)

---

## 📁 Project Structure

```
ExplainableHealthcareComplianceValidator/
│
├── README.md                          # This file
├── main.py                            # Main entry point
├── requirements.txt                   # Python dependencies
│
├── kg/                                # Knowledge Graph Module
│   ├── __init__.py
│   └── ontology.py                   # RDF ontology & rules
│
├── reasoner/                          # Reasoning & Explanation
│   ├── __init__.py
│   ├── semantic_engine.py            # SPARQL validation logic
│   └── explainer.py                  # Explanation generation
│
├── blockchain/                        # Blockchain Integration
│   ├── __init__.py
│   └── blockchain_logger.py          # Web3.py & audit logging
│
├── app/                               # Streamlit Dashboard
│   ├── __init__.py
│   └── dashboard.py                  # Interactive UI
│
└── data/                              # Data Files
    ├── sample_claims.json            # Sample healthcare data
    ├── blockchain_log.json           # Generated blockchain log
    ├── audit_report.json             # Generated audit report
    └── compliance_ontology.ttl       # Generated RDF ontology
```

---

## 💻 Usage

### 1. Basic Validation Workflow

```python
from kg.ontology import get_ontology_graph
from reasoner.semantic_engine import ComplianceValidator
from reasoner.explainer import ExplanabilityEngine

# Initialize
ontology = get_ontology_graph()
validator = ComplianceValidator(ontology)
explainer = ExplanabilityEngine()

# Single validation
result = validator.engine.validate_compliance(
    patient_id="P_001",
    data_type="substance_abuse",
    has_consent=False,
    sender_org="Hospital A",
    receiver_org="Insurance Co"
)

# Explain
explanation = explainer.explain_compliance_result(result)
print(explanation)
```

### 2. Batch Validation

```python
transfers = [
    {
        "patient_id": "P_001",
        "data_type": "substance_abuse",
        "consent": False,
        "sender_org": "Hospital A",
        "receiver_org": "Insurance Co"
    },
    # ... more transfers
]

batch_result = validator.validate_batch(transfers)
print(f"Compliance Rate: {batch_result['compliance_rate']:.1f}%")
print(f"Total Violations: {batch_result['total_violations']}")
```

### 3. Blockchain Logging

```python
from blockchain.blockchain_logger import BlockchainLogger

logger = BlockchainLogger()

# Log validation result
record = logger.log_compliance_result(result)
print(f"Logged: {record['record_hash']}")

# Generate audit report
report = logger.generate_audit_report()
print(f"Compliance Rate: {report['summary']['compliance_rate']:.1f}%")
```

### 4. Dashboard Usage

```bash
# Launch dashboard
streamlit run app/dashboard.py

# Interact with:
# - Dashboard page: Overview and statistics
# - Validate Claims: Select and validate individual/batch claims
# - Blockchain Log: View all logged transactions
# - Batch Analysis: Audit report and visualizations
# - About: System information and regulatory details
```

---

## 🔐 Compliance Rules

### Rule 1: CFR Part 2 - Substance Abuse (CRITICAL)

**Trigger:** `data_type == "substance_abuse" AND consent == false`

**Severity:** CRITICAL

**Violation:**
```
Substance abuse treatment data disclosed without patient authorization
Regulation: 42 CFR Part 2.13
```

**Remediation:**
```
Obtain explicit patient consent or do not share data
```

### Rule 2: HIPAA - General PHI (MEDIUM)

**Trigger:** `data_type in ["general_health", "claim_data"] AND consent == false AND sender_org != receiver_org`

**Severity:** MEDIUM

**Violation:**
```
Healthcare data transferred to external organization without authorization
Regulation: 45 CFR §164.502(b)
```

**Remediation:**
```
Obtain proper Authorization from patient before disclosure
```

### Rule 3: HIPAA - Mental Health (HIGH)

**Trigger:** `data_type == "mental_health" AND consent == false`

**Severity:** HIGH

**Violation:**
```
Mental health data disclosed without patient authorization
Regulation: 45 CFR §164.504(g)
```

**Remediation:**
```
Obtain separate, specific consent for mental health data
```

### Rule 4: HIPAA - HIV/AIDS Status (CRITICAL)

**Trigger:** `data_type == "hiv_status" AND consent == false`

**Severity:** CRITICAL

**Violation:**
```
HIV/AIDS status disclosed without patient authorization
Regulation: 45 CFR §164.521(b)
```

**Remediation:**
```
Obtain explicit patient authorization for HIV/AIDS information sharing
```

---

## 📖 API Documentation

### SemanticReasoningEngine

```python
class SemanticReasoningEngine:
    """Core SPARQL-based compliance validation."""
    
    def validate_compliance(
        patient_id: str,
        data_type: str,
        has_consent: bool,
        sender_org: str,
        receiver_org: str
    ) -> Dict[str, Any]:
        """
        Validate a single data transfer.
        
        Returns:
        {
            "is_compliant": bool,
            "patient_id": str,
            "data_type": str,
            "violations": [
                {
                    "rule_id": str,
                    "violation_type": str,
                    "severity": str,
                    "description": str,
                    "regulation": str,
                    "remediation": str
                }
            ]
        }
        """
    
    def run_sparql_query(query: str) -> List:
        """Execute SPARQL query against knowledge graph."""
```

### ComplianceValidator

```python
class ComplianceValidator:
    """High-level validation interface."""
    
    def validate_batch(transfers: List[Dict]) -> Dict[str, Any]:
        """
        Validate multiple transfers.
        
        Returns batch statistics with individual result details.
        """
```

### ExplanabilityEngine

```python
class ExplanabilityEngine:
    """Generates human-readable explanations."""
    
    def explain_compliance_result(result: Dict) -> str:
        """Generate detailed explanation for single result."""
    
    def explain_batch_results(batch_result: Dict) -> str:
        """Generate summary explanation for batch."""
    
    def generate_json_explanation(result: Dict) -> Dict:
        """Generate structured JSON explanation."""
```

### BlockchainLogger

```python
class BlockchainLogger:
    """Blockchain logging and audit functionality."""
    
    def log_compliance_result(result: Dict) -> Dict:
        """Log validation result to blockchain."""
    
    def get_violation_records() -> List[Dict]:
        """Retrieve all violation records."""
    
    def generate_audit_report() -> Dict:
        """Generate comprehensive audit report."""
    
    def export_transaction_log_json(filepath: str) -> None:
        """Export all transactions to JSON file."""
```

---

## ⛓️ Blockchain Integration

### Local Development Setup (Ganache)

#### Option 1: Ganache CLI

```bash
# Install Ganache
npm install -g ganache-cli

# Run local network
ganache-cli --deterministic --accounts 10 --host-machine-name localhost
```

#### Option 2: Ganache Desktop

1. Download from https://trufflesuite.com/ganache/
2. Create a new Ethereum workspace
3. Configure for port 8545 (default)
4. Note the network address

### Smart Contract Deployment

The system includes a sample Solidity contract for full blockchain integration:

```solidity
// See: blockchain/blockchain_logger.py > SimpleSmartContractABI.SOLIDITY_CODE

contract ComplianceLogger {
    struct ComplianceRecord {
        bytes32 recordHash;
        string patientId;
        bool isCompliant;
        uint256 violationCount;
        uint256 timestamp;
    }
    
    function logComplianceResult(...) public returns (uint256) { ... }
    function getRecord(uint256 _index) public view returns (...) { ... }
}
```

### Connecting to Ganache

```python
from web3 import Web3
from blockchain.blockchain_logger import BlockchainLogger

# Connect to Ganache
w3 = Web3(Web3.HTTPProvider('http://localhost:8545'))

# Deploy or load contract
contract = w3.eth.contract(address=CONTRACT_ADDRESS, abi=CONTRACT_ABI)

# Initialize logger
logger = BlockchainLogger(w3=w3, contract_address=CONTRACT_ADDRESS, 
                         contract_abi=CONTRACT_ABI)

# Log results
record = logger.log_compliance_result(validation_result)
```

### Current Mode (Standalone)

The system operates in **standalone mode** by default:
- Creates in-memory transaction logs
- No external blockchain connection required
- Perfect for development and testing
- Can be upgraded with blockchain connection

### Transaction Record Format

```json
{
    "record_hash": "0x...",
    "timestamp": "2024-03-20T10:30:00",
    "transaction_status": "logged_locally",
    "data": {
        "patient_id": "P_001",
        "data_type": "substance_abuse",
        "is_compliant": false,
        "violation_count": 1,
        "violations": [
            {
                "rule_id": "CFR_2_§2.13",
                "violation_type": "CFR Part 2",
                "severity": "CRITICAL"
            }
        ]
    }
}
```

---

## ⚙️ Advanced Configuration

### Adding Custom Compliance Rules

Edit `kg/ontology.py`:

```python
# In get_ontology_graph() function

# Define new rule
rule_uri = CFR2.MyCustomRule
ontology_graph.add((rule_uri, RDF.type, HCO.ComplianceRule))
ontology_graph.add((rule_uri, RDFS.comment, Literal("My custom rule description")))
```

Then update `reasoner/semantic_engine.py`:

```python
def validate_compliance(self, ...):
    # Add new rule check
    if your_condition:
        result["is_compliant"] = False
        violation = {
            "rule_id": "CUSTOM_RULE_001",
            "violation_type": "Custom",
            "severity": "HIGH",
            # ... details
        }
        result["violations"].append(violation)
```

### Extending with New Data Types

In `kg/ontology.py`:

```python
# Add to data_types list
("your_data_type", "Your Data Type Label", "Description of your data type")

# This automatically creates the RDF resource
dt_uri = DATA.your_data_type
```

### Custom Explanation Templates

In `reasoner/explainer.py`:

```python
REGULATION_DESCRIPTIONS = {
    "YOUR_REGULATION": {
        "title": "Your Regulation Title",
        "authority": "Regulatory Authority",
        "summary": "Summary description"
    }
}
```

### Dashboard Customization

Edit `app/dashboard.py` to:
- Add new pages or tabs
- Customize styling
- Add additional visualizations
- Integrate external services

---

## 🐛 Troubleshooting

### Issue 1: "ModuleNotFoundError: No module named 'rdflib'"

**Solution:**
```bash
pip install -r requirements.txt
```

### Issue 2: "Streamlit not found"

**Solution:**
```bash
pip install streamlit>=1.28.0
```

### Issue 3: Ganache connection fails

**Solution:**
- Ensure Ganache is running on port 8545
- Check firewall settings
- Verify Web3 connection string
- Falls back to standalone mode automatically

### Issue 4: "No transactions logged"

**Solution:**
- Run `python main.py` first to process sample data
- Check `data/blockchain_log.json` has content
- Dashboard reads from local transaction log

### Issue 5: Sample data not loading

**Solution:**
- Verify `data/sample_claims.json` exists
- Check file format is valid JSON
- Run from project root directory

---

## 📊 Output Files

The system generates several output files:

### 1. **compliance_ontology.ttl**
RDF/Turtle format ontology with all rules and definitions

### 2. **blockchain_log.json**
All logged compliance validation records

```json
[
    {
        "record_hash": "0x...",
        "timestamp": "2024-03-20T10:30:00",
        "data": { ... validation result ... }
    }
]
```

### 3. **audit_report.json**
Comprehensive audit statistics and summaries

### 4. **batch_validation_results.json**
Detailed results from batch validation run

---

## 🔍 Example Scenarios

### Scenario 1: Substance Abuse Without Consent

**Input:**
```json
{
    "patient_id": "P_001",
    "data_type": "substance_abuse",
    "consent": false,
    "sender_org": "Treatment Center",
    "receiver_org": "Insurance Company"
}
```

**Output:**
```
Status: ❌ NON-COMPLIANT

Violation: CFR Part 2 §2.13
Severity: CRITICAL
Description: Substance abuse treatment data disclosed without authorization
Remediation: Obtain explicit patient consent
```

### Scenario 2: General Health With Consent

**Input:**
```json
{
    "patient_id": "P_002",
    "data_type": "general_health",
    "consent": true,
    "sender_org": "Hospital A",
    "receiver_org": "Hospital B"
}
```

**Output:**
```
Status: ✅ COMPLIANT

No violations found.
All regulatory requirements satisfied.
```

---

## 📚 Research & References

### HIPAA (45 CFR Parts 160-164)
- [HIPAA Privacy Rule](https://www.hhs.gov/hipaa/for-professionals/privacy/index.html)
- [HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/index.html)
- [Breach Notification Rule](https://www.hhs.gov/hipaa/for-professionals/breach-notification-rule/index.html)

### CFR Part 2 (42 CFR Part 2)
- [Federal Confidentiality Rules](https://www.ecfr.gov/current/title-42/part-2)
- [Substance Abuse Treatment Records Protection](https://www.samhsa.gov/about-we-are/organizations/csat)

### Semantic Web Technologies
- [RDFLib Documentation](https://rdflib.readthedocs.io/)
- [SPARQL Query Language](https://www.w3.org/TR/sparql11-overview/)
- [OWL 2 Specification](https://www.w3.org/TR/owl2-overview/)

### Blockchain for Healthcare
- [Web3.py Documentation](https://web3py.readthedocs.io/)
- [Ethereum Smart Contracts](https://ethereum.org/en/developers/docs/smart-contracts/)
- [Ganache Documentation](https://docs.trufflesuite.com/ganache)

---

## 📝 License & Attribution

This is a research prototype developed for educational purposes.

### Citations

If you use this system in research, please cite:

```bibtex
@software{healthcare_compliance_2024,
    title={Real-Time HIPAA + CFR Part 2 Compliance Validator with Explainable Alerts},
    author={Your Name},
    year={2024},
    note={GitHub Repository - Research Prototype}
}
```

---

## 👥 Contributing

This is a prototype for educational and research purposes. For suggestions:

1. Identify the issue or enhancement
2. Document the change
3. Test thoroughly
4. Provide a clear description

---

## 📞 Support

For questions or issues:

1. Check the **Troubleshooting** section
2. Review the **API Documentation**
3. Examine sample code in `main.py`
4. Check the **About** section in dashboard

---

## 🎓 Educational Value

This prototype demonstrates:

- ✅ Regulatory compliance modeling
- ✅ Semantic web technologies (RDF/OWL/SPARQL)
- ✅ Explainable AI/reasoning
- ✅ Blockchain for audit trails
- ✅ Full-stack application development
- ✅ Healthcare IT best practices

Perfect for courses in:
- Healthcare IT and Compliance
- Knowledge Graphs and Semantic Web
- Blockchain Technology
- Applied AI/Explainability
- Healthcare Informatics

---

**Last Updated:** March 2024

**Status:** ✅ Fully Functional Prototype

**Version:** 1.0.0
