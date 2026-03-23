# Quick Start Guide

## 🚀 Get Started in 2 Minutes

### Step 1: Setup Environment
```bash
cd ExplainableHealthcareComplianceValidator
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### Step 2: Run the Demo
```bash
python3 main.py
```

**Expected Output:**
- ✅ Loads 10 sample healthcare claims
- ✅ Validates compliance (50% compliant, 50% violations)
- ✅ Detects 5 violations (2 CRITICAL, 2 HIGH, 1 MEDIUM)
- ✅ Generates 4 JSON output files

### Step 3: Launch Dashboard
```bash
streamlit run app/dashboard.py
```

**Access:** Opens at http://localhost:8501

---

## 📊 Dashboard Features

### Page 1: Dashboard
- Overview statistics
- Compliance rate visualization
- Recent violations list

### Page 2: Validate Claims
- Select individual claims or batch validate
- View compliance results
- See violation details with regulatory citations

### Page 3: Blockchain Log
- View all logged transactions
- Export to JSON for auditing
- Examine individual transaction details

### Page 4: Batch Analysis
- Compliance statistics
- Violations by severity
- Violations by organization and data type

### Page 5: About
- System overview
- Features and technology stack
- Regulatory framework documentation
- Research references

---

## 📋 Sample Data

**Default Sample Locations:**
- `data/sample_claims.json` - 10 test healthcare claims
- `data/audit_report.json` - Generated audit statistics
- `data/blockchain_log.json` - Transaction log

**Sample Claims Include:**
- ✅ Compliant transfers with consent
- ❌ Violations (substance abuse, mental health, HIV without consent)
- Mixed organizations and data types

---

## 🔐 Key Compliance Rules

| Rule | Severity | Trigger | Regulation |
|------|----------|---------|-----------|
| Substance Abuse | 🔴 CRITICAL | No consent | CFR Part 2 §2.13 |
| Mental Health | 🟠 HIGH | No consent | HIPAA §164.504 |
| HIV/AIDS Status | 🔴 CRITICAL | No consent | HIPAA §164.521 |
| General PHI | 🟡 MEDIUM | External transfer w/o consent | HIPAA §164.502 |

---

## 💾 Generated Output Files

After running `main.py`, these files are generated:

1. **kg/compliance_ontology.ttl**
   - RDF/Turtle format ontology
   - All rules and definitions

2. **data/blockchain_log.json**
   - All validated transactions
   - Transaction hashes and metadata

3. **data/audit_report.json**
   - Compliance statistics
   - Severity breakdown
   - Violations by organization/data type

4. **data/batch_validation_results.json**
   - Detailed per-claim results
   - All violations with references

---

## 🔍 Example: Single Claim Validation

```python
from kg.ontology import get_ontology_graph
from reasoner.semantic_engine import ComplianceValidator
from reasoner.explainer import ExplanabilityEngine

# Initialize
ontology = get_ontology_graph()
validator = ComplianceValidator(ontology)
explainer = ExplanabilityEngine()

# Validate
result = validator.engine.validate_compliance(
    patient_id="P_001",
    data_type="substance_abuse",
    has_consent=False,  # ❌ No consent
    sender_org="Treatment Center",
    receiver_org="Insurance Company"
)

# Explain
print(explainer.explain_compliance_result(result))
```

**Output:**
```
❌ NON-COMPLIANT

VIOLATION DETECTED:
- Rule: CFR_2_§2.13
- Severity: CRITICAL
- Regulation: 42 CFR Part 2.13
- Issue: Substance abuse treatment data disclosed without authorization
- Remediation: Obtain explicit patient consent or do not share data
```

---

## 🛠️ Troubleshooting

### Issue: "ModuleNotFoundError: No module named 'rdflib'"
**Solution:** Reinstall packages
```bash
pip install -r requirements.txt
```

### Issue: Port 8501 already in use
**Solution:** Use different port
```bash
streamlit run app/dashboard.py --server.port 8502
```

### Issue: "No transactions logged"
**Solution:** Run main.py first to generate sample data
```bash
python3 main.py
```

---

## 📚 Full Documentation

See [README.md](README.md) for:
- Complete architecture overview
- Detailed API documentation
- Blockchain integration guide
- Adding custom compliance rules
- Regulatory framework explanation
- Advanced configuration

---

## 🎓 Educational Use

This prototype demonstrates:
- ✅ Knowledge Graphs & Semantic Web (RDF/OWL/SPARQL)
- ✅ Explainable AI & Reasoning
- ✅ Healthcare Compliance & Regulations
- ✅ Blockchain for Audit Trails
- ✅ Full-Stack Web Application Development

Perfect for learning:
- Healthcare IT compliance
- Semantic web technologies
- Blockchain fundamentals
- Explainability in AI systems

---

## 🔗 Important Links

- **HIPAA Privacy Rule:** https://www.hhs.gov/hipaa/for-professionals/privacy/index.html
- **CFR Part 2:** https://www.ecfr.gov/current/title-42/part-2
- **RDFLib Docs:** https://rdflib.readthedocs.io/
- **Streamlit Docs:** https://docs.streamlit.io/
- **Web3.py Docs:** https://web3py.readthedocs.io/

---

**Version:** 1.0.0 | **Status:** ✅ Fully Functional | **Last Updated:** March 2024
