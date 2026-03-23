# System Architecture & Component Integration

## Overview Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        Healthcare Data Exchange                         │
│                                                                         │
│  Patient A (Consent: ✅)  →  Patient B (Consent: ❌)  →  Patient C   │
└─────────────────────────────────────────────────────────────────────────┘
                                  │
                                  ▼
                    ┌─────────────────────────┐
                    │  Sample Claims Data     │
                    │  (JSON Format)          │
                    └────────────┬────────────┘
                                 │
                                 ▼
        ┌────────────┬───────────────────────┬────────────┐
        │            │                       │            │
        ▼            ▼                       ▼            ▼
   ┌────────┐  ┌──────────────┐  ┌────────────────┐  ┌──────────────┐
   │Patient │  │  DataType    │  │  Consent      │  │Organization │
   │Records │  │  (Sensitive) │  │  (true/false) │  │  (Sender/RX) │
   └────────┘  └──────────────┘  └────────────────┘  └──────────────┘
        │            │                   │                    │
        └────────────┴───────────────────┴────────────────────┘
                             │
                             ▼
                ┌─────────────────────────────┐
                │  RDF Ontology Knowledge     │
                │  Graph (kg/ontology.py)     │
                │                             │
                │  • HIPAA Rules              │
                │  • CFR Part 2 Rules         │
                │  • Data Type Definitions    │
                │  • Compliance Rules         │
                └────────────┬────────────────┘
                             │
                             ▼
              ┌──────────────────────────────┐
              │  Semantic Reasoning Engine   │
              │  (reasoning/semantic_       │
              │   engine.py)                │
              │                             │
              │  For each claim:            │
              │  ✓ Check Rule 1: CFR Part 2 │
              │  ✓ Check Rule 2: HIPAA PHI  │
              │  ✓ Check Rule 3: Mental Hlth│
              │  ✓ Check Rule 4: HIV Status │
              │                             │
              │  Returns:                   │
              │  - is_compliant (bool)      │
              │  - violations[] (array)     │
              │  - severity levels          │
              └────────────┬─────────────────┘
                           │
                  ┌────────┴────────┐
                  │                 │
            ✅ COMPLIANT       ❌ NON-COMPLIANT
                  │                 │
                  └────────┬────────┘
                           │
                           ▼
              ┌──────────────────────────────┐
              │  Explainability Engine       │
              │  (reasoner/explainer.py)     │
              │                             │
              │  Converts violations to:    │
              │  • Human-readable text      │
              │  • HTML formatted reports   │
              │  • JSON structured data     │
              │  • Regulatory citations    │
              │  • Remediation guidance     │
              └────────────┬─────────────────┘
                           │
                           ▼
              ┌──────────────────────────────┐
              │  Blockchain Logger          │
              │  (blockchain/blockchain_    │
              │   logger.py)                │
              │                             │
              │  • Hash compliance record   │
              │  • Log to transaction list  │
              │  • Generate audit trail     │
              │  • Export JSON logs         │
              └────────────┬─────────────────┘
                           │
                           ▼
              ┌──────────────────────────────┐
              │  Dashboard & Reports        │
              │  (app/dashboard.py)         │
              │                             │
              │  • Real-time monitoring     │
              │  • Claim validation UI      │
              │  • Transaction explorer     │
              │  • Audit reports            │
              │  • Data visualizations      │
              └──────────────────────────────┘
```

---

## Module Interaction Flow

### 1. Data Ingestion
**Input:** `data/sample_claims.json`
```json
{
  "patient_id": "P_001",
  "data_type": "substance_abuse",
  "consent": false,
  "sender_org": "Hospital A",
  "receiver_org": "Insurance Co"
}
```

### 2. Knowledge Graph Lookup
**Component:** `kg/ontology.py`
```
Is data_type in KB? 
  ✅ substance_abuse → CFR Part 2 Protected
  ✅ mental_health → HIPAA Psychotherapy Notes
  ✅ hiv_status → HIPAA Special Category
  ✅ general_health → HIPAA Protected
  ✅ claim_data → HIPAA Billing Data
```

### 3. Rule Matching
**Component:** `reasoner/semantic_engine.py`
```
Check Rules Sequential:
  1. IF data_type="substance_abuse" AND consent=false 
     THEN violation type=CFR_Part_2, severity=CRITICAL

  2. IF data_type="mental_health" AND consent=false 
     THEN violation type=HIPAA, severity=HIGH

  3. IF data_type="hiv_status" AND consent=false 
     THEN violation type=HIPAA, severity=CRITICAL

  4. IF external_transfer=true AND consent=false 
     THEN violation type=HIPAA, severity=MEDIUM
```

### 4. Violation Detection
**Output:**
```python
{
  "is_compliant": False,
  "violations": [
    {
      "rule_id": "CFR_2_§2.13",
      "violation_type": "CFR Part 2",
      "severity": "CRITICAL",
      "description": "Substance abuse treatment data disclosed without authorization",
      "regulation": "42 CFR Part 2.13",
      "remediation": "Obtain explicit patient consent"
    }
  ]
}
```

### 5. Explanation Generation
**Component:** `reasoner/explainer.py`
```
VIOLATION DETECTED
Severity: CRITICAL
Rule: CFR_2_§2.13
Type: CFR Part 2
Regulation: 42 CFR Part 2.13

Violation Details:
Substance abuse treatment data disclosed without patient authorization

Data Category Affected:
Substance Abuse Treatment Information

Required Remediation:
Obtain explicit patient consent or do not share data
```

### 6. Logging & Audit
**Component:** `blockchain/blockchain_logger.py`
```
Log Record:
{
  "record_hash": "0x...",
  "timestamp": "2024-03-23T18:16:22",
  "data": { ...violation data... },
  "transaction_status": "logged_locally"
}
```

### 7. Dashboard Display
**Component:** `app/dashboard.py`
```
DASHBOARD PAGE:
- Total Violations: 5
- Critical: 2 🔴
- High: 2 🟠
- Medium: 1 🟡

VIOLATION DETAILS:
Patient P_001: substance_abuse without consent
  ❌ CRITICAL - CFR Part 2 §2.13
  Action: Require explicit consent
```

---

## Database Schema (In-Memory)

### Compliance Record Table
```
compliance_records:
- record_hash: SHA256 hash of record data
- patient_id: Unique patient identifier
- data_type: Type of healthcare data
- is_compliant: Boolean compliance status
- violation_count: Number of violations
- violations: Array of violation objects
- timestamp: ISO 8601 timestamp
- transaction_status: "logged_locally" | "confirmed"
```

### Violation Object Schema
```
violation:
- rule_id: Regulatory rule identifier
- violation_type: "HIPAA" | "CFR Part 2"
- severity: "CRITICAL" | "HIGH" | "MEDIUM" | "LOW"
- description: Human-readable description
- regulation: Specific regulation citation
- remediation: How to fix the violation
```

---

## API Endpoints Summary

### SemanticReasoningEngine

```python
# Single Validation
result = engine.validate_compliance(
    patient_id="P_001",
    data_type="substance_abuse",
    has_consent=False,
    sender_org="Hospital",
    receiver_org="Insurance"
)

# SPARQL Query
results = engine.run_sparql_query("""
    SELECT ?transfer ?patient ?consent
    WHERE { ... }
""")

# Detect Violations
violations = engine.detect_violations_sparql()
```

### ComplianceValidator

```python
# Batch Validation
batch_result = validator.validate_batch([
    {'patient_id': 'P_001', 'data_type': 'substance_abuse', ...},
    {'patient_id': 'P_002', 'data_type': 'general_health', ...},
])

# Returns:
# {
#   "total_transfers": 2,
#   "compliant": 1,
#   "non_compliant": 1,
#   "total_violations": 1,
#   "compliance_rate": 50.0,
#   "results": [...]
# }
```

### ExplanabilityEngine

```python
# Single Result Explanation
text = explainer.explain_compliance_result(result)

# Batch Results Summary
summary = explainer.explain_batch_results(batch_result)

# JSON Format
json_explain = explainer.generate_json_explanation(result)
```

### BlockchainLogger

```python
# Log Result
record = logger.log_compliance_result(validation_result)

# Get Transactions
logs = logger.get_transaction_log()

# Patient Records
patient_records = logger.get_records_for_patient("P_001")

# Violations Only
violations = logger.get_violation_records()

# Audit Report
report = logger.generate_audit_report()

# Export
logger.export_transaction_log_json("output.json")
```

---

## Data Flow Example: End-to-End

### Step 1: Input
```json
{
  "transfer_id": "TRX_001",
  "patient_id": "P_001",
  "data_type": "substance_abuse",
  "consent": false,
  "sender_org": "Addiction Treatment Center",
  "receiver_org": "Insurance Company"
}
```

### Step 2: Validation
```python
result = validator.engine.validate_compliance(
    patient_id="P_001",
    data_type="substance_abuse",
    has_consent=False,
    sender_org="Addiction Treatment Center",
    receiver_org="Insurance Company"
)
```

### Step 3: Engine Check
```
✓ Load ontology
✓ Check Rule 1: substance_abuse AND consent=false?
  YES → VIOLATION DETECTED
  rule_id: CFR_2_§2.13
  severity: CRITICAL
```

### Step 4: Set Flags
```python
result = {
    "is_compliant": False,
    "violations": [
        {
            "rule_id": "CFR_2_§2.13",
            "violation_type": "CFR Part 2",
            "severity": "CRITICAL",
            "description": "Substance abuse treatment data disclosed without authorization",
            "regulation": "42 CFR Part 2.13",
            "remediation": "Obtain explicit patient consent"
        }
    ]
}
```

### Step 5: Explanation
```
╔═══════════════════════════════════════════════════════════════════╗
║ 🚨 COMPLIANCE VIOLATION DETECTED
╠═══════════════════════════════════════════════════════════════════╣
║ Severity: CRITICAL
║ Rule: CFR_2_§2.13
║ Type: CFR Part 2
║ Regulation Code: 42 CFR Part 2.13
╠═══════════════════════════════════════════════════════════════════╣
║ Violation Details:
║ Substance abuse treatment data disclosed without patient authorization
╚═══════════════════════════════════════════════════════════════════╝
```

### Step 6: Logging
```json
{
    "record_hash": "0x3a4f2c8b...",
    "timestamp": "2024-03-23T18:16:22",
    "data": {
        "patient_id": "P_001",
        "data_type": "substance_abuse",
        "is_compliant": false,
        "violation_count": 1
    },
    "transaction_status": "logged_locally"
}
```

### Step 7: Report
```
Compliance Audit Report
- Patient P_001: NON-COMPLIANT
- Data Type: substance_abuse
- Violations: 1 (CRITICAL)
- Regulation: CFR Part 2 §2.13
- Status: Requires immediate remediation
```

---

## Technology Stack Mapping

| Component | Technology | Purpose | File |
|-----------|-----------|---------|------|
| Knowledge Graph | RDFLib | Semantic data representation | kg/ontology.py |
| Reasoning | SPARQL | Query-based rule matching | reasoner/semantic_engine.py |
| Explanation | Python | Text formatting & generation | reasoner/explainer.py |
| Blockchain | Web3.py | Immutable audit trail | blockchain/blockchain_logger.py |
| Dashboard | Streamlit | Interactive web UI | app/dashboard.py |
| Server | Ganache (optional) | Local Ethereum testing | blockchain_logger.py |

---

## Scalability Notes

### Current Architecture
- In-memory transaction logging
- Single-threaded processing
- Batch processing mode available
- Exports to JSON for archive

### For Production Scaling
- Use actual blockchain (Ethereum, Hyperledger)
- Database backend (PostgreSQL, MongoDB)
- Message queue (RabbitMQ, Kafka)
- Distributed SPARQL endpoint
- Microservices architecture
- API gateway with caching
- Horizontal scaling of validators

### Performance Characteristics
- Single validation: ~10ms
- Batch of 100: ~1s
- Ontology load: ~50ms
- Memory footprint: ~50MB baseline

---

**Document Version:** 1.0 | **Status:** Reference Architecture | **Updated:** March 2024
