"""
Streamlit Dashboard for Healthcare Compliance Validator

Interactive UI for validating compliance, viewing results, and monitoring the blockchain log.
"""

import streamlit as st
import json
import pandas as pd
from datetime import datetime
from pathlib import Path

# Add parent directory to path for imports
import sys
sys.path.insert(0, str(Path(__file__).parent.parent))

from kg.ontology import get_ontology_graph, get_namespaces, save_ontology
from reasoner.semantic_engine import ComplianceValidator
from reasoner.explainer import ExplanabilityEngine
from blockchain.blockchain_logger import BlockchainLogger


# ============================================================================
# PAGE CONFIGURATION
# ============================================================================

st.set_page_config(
    page_title="Healthcare Compliance Validator",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better UI
st.markdown("""
<style>
    .violation-critical {
        background-color: #ffcccc;
        padding: 10px;
        border-left: 4px solid #cc0000;
        border-radius: 5px;
    }
    .violation-high {
        background-color: #ffe6cc;
        padding: 10px;
        border-left: 4px solid #ff6600;
        border-radius: 5px;
    }
    .violation-medium {
        background-color: #ffffcc;
        padding: 10px;
        border-left: 4px solid #ffcc00;
        border-radius: 5px;
    }
    .compliant {
        background-color: #ccffcc;
        padding: 10px;
        border-left: 4px solid #00cc00;
        border-radius: 5px;
    }
    .header-main {
        font-size: 30px;
        font-weight: bold;
        color: #1f77b4;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================================
# SESSION STATE INITIALIZATION
# ============================================================================

@st.cache_resource
def initialize_components():
    """Initialize compliance validator components."""
    ontology_graph = get_ontology_graph()
    validator = ComplianceValidator(ontology_graph)
    explainer = ExplanabilityEngine()
    blockchain_logger = BlockchainLogger()
    return validator, explainer, blockchain_logger


# ============================================================================
# SIDEBAR NAVIGATION
# ============================================================================

st.sidebar.markdown("## 🏥 Healthcare Compliance Validator")
st.sidebar.markdown("---")

page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Validate Claims", "Blockchain Log", "Batch Analysis", "About"]
)

st.sidebar.markdown("---")
st.sidebar.markdown("### ℹ️ About This System")
st.sidebar.markdown("""
Real-time HIPAA + CFR Part 2 compliance validator with:
- RDF-based semantic reasoning
- Explainable violation detection
- Blockchain logging
- Audit trails
""")

# ============================================================================
# PAGE: DASHBOARD
# ============================================================================

if page == "Dashboard":
    st.markdown('<p class="header-main">🏥 Healthcare Compliance Dashboard</p>', 
                unsafe_allow_html=True)
    st.markdown("---")
    
    validator, explainer, blockchain_logger = initialize_components()
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.metric("Total Logged Transactions", len(blockchain_logger.get_transaction_log()), None)
    
    with col2:
        compliant = sum(1 for tx in blockchain_logger.get_transaction_log() 
                       if tx.get("data", {}).get("is_compliant"))
        st.metric("Compliant Records", compliant, None)
    
    with col3:
        non_compliant = len(blockchain_logger.get_transaction_log()) - compliant
        st.metric("Violations Found", non_compliant, None)
    
    st.markdown("---")
    
    # Display blockchain audit report
    if blockchain_logger.get_transaction_log():
        report = blockchain_logger.generate_audit_report()
        
        st.subheader("📊 Compliance Statistics")
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Compliance Rate", 
                     f"{report['summary']['compliance_rate']:.1f}%")
        
        with col2:
            st.metric("Total Violations", 
                     report['summary']['total_violations'])
        
        with col3:
            st.metric("Critical Issues", 
                     report['severity_breakdown']['CRITICAL'])
        
        with col4:
            st.metric("High Priority", 
                     report['severity_breakdown']['HIGH'])
        
        # Severity distribution
        st.subheader("🎯 Severity Breakdown")
        severity_data = {
            "CRITICAL 🔴": report['severity_breakdown']['CRITICAL'],
            "HIGH 🟠": report['severity_breakdown']['HIGH'],
            "MEDIUM 🟡": report['severity_breakdown']['MEDIUM'],
            "LOW 🟢": report['severity_breakdown']['LOW'],
        }
        st.bar_chart(severity_data)
        
        # Recent violations
        if blockchain_logger.get_violation_records():
            st.subheader("⚠️ Recent Violations")
            violation_records = blockchain_logger.get_violation_records()[-5:]
            
            for record in violation_records:
                data = record.get("data", {})
                with st.expander(f"Patient {data.get('patient_id')} - {data.get('data_type')}"):
                    st.write(f"**Sender:** {data.get('sender_org')}")
                    st.write(f"**Receiver:** {data.get('receiver_org')}")
                    st.write(f"**Violations:** {len(data.get('violations', []))}")
                    for v in data.get('violations', []):
                        st.write(f"- {v.get('rule_id')}: {v.get('violation_type')} ({v.get('severity')})")
    else:
        st.info("No transactions logged yet. Start by validating claims!")


# ============================================================================
# PAGE: VALIDATE CLAIMS
# ============================================================================

elif page == "Validate Claims":
    st.markdown('<p class="header-main">✅ Validate Healthcare Claims</p>', 
                unsafe_allow_html=True)
    st.markdown("---")
    
    validator, explainer, blockchain_logger = initialize_components()
    
    # Load sample data
    sample_data_path = Path(__file__).parent.parent / "data" / "sample_claims.json"
    
    if sample_data_path.exists():
        with open(sample_data_path) as f:
            sample_data = json.load(f)
        
        claims = sample_data.get("claims_batch_001", [])
        
        st.subheader("📋 Select Claims to Validate")
        
        # Create dataframe for display
        claims_df = pd.DataFrame([
            {
                "ID": c.get("transfer_id"),
                "Patient": c.get("patient_id"),
                "Data Type": c.get("data_type"),
                "Consent": c.get("consent"),
                "Sender": c.get("sender_org", "")[:20] + "...",
                "Receiver": c.get("receiver_org", "")[:20] + "...",
            }
            for c in claims
        ])
        
        st.dataframe(claims_df, use_container_width=True)
        
        # Validation options
        col1, col2 = st.columns(2)
        
        with col1:
            selected_claim_id = st.selectbox(
                "Select a claim to validate:",
                [c.get("transfer_id") for c in claims]
            )
        
        with col2:
            validate_all = st.checkbox("Or validate all claims in batch")
        
        if st.button("🔍 Validate", use_container_width=True):
            if validate_all:
                # Batch validation
                st.subheader("📊 Batch Validation Results")
                
                # Prepare transfers
                transfers = [
                    {
                        "patient_id": c.get("patient_id"),
                        "data_type": c.get("data_type"),
                        "consent": c.get("consent"),
                        "sender_org": c.get("sender_org"),
                        "receiver_org": c.get("receiver_org"),
                    }
                    for c in claims
                ]
                
                # Validate batch
                batch_result = validator.validate_batch(transfers)
                
                # Display summary
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Total Claims", batch_result['total_transfers'])
                with col2:
                    st.metric("Compliant", batch_result['compliant'])
                with col3:
                    st.metric("Non-Compliant", batch_result['non_compliant'])
                
                # Log to blockchain
                for result in batch_result['results']:
                    blockchain_logger.log_compliance_result(result)
                
                # Display explanation
                st.markdown("### 📝 Batch Analysis Report")
                explanation = explainer.explain_batch_results(batch_result)
                st.text(explanation)
                
                # Show individual results
                st.markdown("### 🔍 Individual Claim Results")
                for result in batch_result['results']:
                    status = "✅ COMPLIANT" if result['is_compliant'] else "❌ NON-COMPLIANT"
                    with st.expander(f"{status} - Patient {result['patient_id']}"):
                        st.write(explainer.explain_single_violation(
                            {"description": f"Data Type: {result['data_type']}, Consent: {result['has_consent']}"}
                        ) if result['violations'] else "No violations found.")
                        if result['violations']:
                            for v in result['violations']:
                                st.markdown(explainer.explain_single_violation(v))
            
            else:
                # Single claim validation
                selected_claim = next((c for c in claims if c.get("transfer_id") == selected_claim_id), None)
                
                if selected_claim:
                    result = validator.engine.validate_compliance(
                        patient_id=selected_claim.get("patient_id"),
                        data_type=selected_claim.get("data_type"),
                        has_consent=selected_claim.get("consent"),
                        sender_org=selected_claim.get("sender_org"),
                        receiver_org=selected_claim.get("receiver_org"),
                    )
                    
                    # Log to blockchain
                    tx_record = blockchain_logger.log_compliance_result(result)
                    
                    # Display result
                    st.markdown("---")
                    st.markdown("### 📋 Validation Result")
                    st.markdown(explainer.explain_compliance_result(result))
                    
                    # Show transaction record
                    st.markdown("### 🔗 Blockchain Record")
                    st.json(tx_record)
    else:
        st.error("Sample claims data not found!")


# ============================================================================
# PAGE: BLOCKCHAIN LOG
# ============================================================================

elif page == "Blockchain Log":
    st.markdown('<p class="header-main">🔗 Blockchain Transaction Log</p>', 
                unsafe_allow_html=True)
    st.markdown("---")
    
    validator, explainer, blockchain_logger = initialize_components()
    
    transactions = blockchain_logger.get_transaction_log()
    
    if transactions:
        st.subheader(f"📊 Transaction Log ({len(transactions)} entries)")
        
        # Create dataframe
        tx_data = []
        for tx in transactions:
            data = tx.get("data", {})
            tx_data.append({
                "Timestamp": tx.get("timestamp"),
                "Patient ID": data.get("patient_id"),
                "Data Type": data.get("data_type"),
                "Status": "✅ Compliant" if data.get("is_compliant") else "❌ Non-Compliant",
                "Violations": data.get("violation_count"),
                "Hash": tx.get("record_hash", "")[:16] + "...",
            })
        
        tx_df = pd.DataFrame(tx_data)
        st.dataframe(tx_df, use_container_width=True)
        
        # Export option
        col1, col2 = st.columns(2)
        
        with col1:
            if st.button("💾 Export as JSON"):
                export_path = Path(__file__).parent.parent / "data" / "blockchain_log.json"
                blockchain_logger.export_transaction_log_json(str(export_path))
                st.success(f"Log exported to {export_path}")
        
        # Detailed view
        st.markdown("---")
        st.subheader("🔍 Transaction Details")
        
        selected_tx_index = st.number_input("Select transaction index:", 
                                           min_value=0, 
                                           max_value=len(transactions)-1)
        
        selected_tx = transactions[selected_tx_index]
        st.json(selected_tx)
        
    else:
        st.info("No transactions logged yet. Validate some claims first!")


# ============================================================================
# PAGE: BATCH ANALYSIS
# ============================================================================

elif page == "Batch Analysis":
    st.markdown('<p class="header-main">📊 Batch Analysis & Audit Report</p>', 
                unsafe_allow_html=True)
    st.markdown("---")
    
    validator, explainer, blockchain_logger = initialize_components()
    
    if blockchain_logger.get_transaction_log():
        report = blockchain_logger.generate_audit_report()
        
        st.subheader("📈 Compliance Audit Report")
        st.write(f"**Report Generated:** {report['report_generated']}")
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Transactions", report['summary']['total_transactions'])
        with col2:
            st.metric("Compliant", report['summary']['compliant'])
        with col3:
            st.metric("Non-Compliant", report['summary']['non_compliant'])
        with col4:
            st.metric("Compliance Rate %", f"{report['summary']['compliance_rate']:.1f}%")
        
        st.markdown("---")
        
        # Severity breakdown
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("🎯 Violations by Severity")
            severity_chart_data = report['severity_breakdown']
            st.bar_chart(severity_chart_data)
        
        with col2:
            st.subheader("📋 Violations by Organization")
            org_data = report['violations_by_organization']
            if org_data:
                st.bar_chart(org_data)
            else:
                st.info("No organization-level violations found")
        
        # Data types summary
        st.markdown("---")
        st.subheader("🏷️ Violations by Data Type")
        data_type_summary = report['data_types_involved']
        if data_type_summary:
            st.bar_chart(data_type_summary)
        else:
            st.info("No data type violations found")
        
        # Export report
        if st.button("💾 Export Audit Report"):
            export_path = Path(__file__).parent.parent / "data" / "audit_report.json"
            with open(export_path, 'w') as f:
                json.dump(report, f, indent=2, default=str)
            st.success(f"Report exported to {export_path}")
    
    else:
        st.info("No transactions to analyze. Validate claims first!")


# ============================================================================
# PAGE: ABOUT
# ============================================================================

elif page == "About":
    st.markdown('<p class="header-main">ℹ️ About This System</p>', 
                unsafe_allow_html=True)
    st.markdown("---")
    
    st.markdown("""
    ## Real-Time HIPAA + CFR Part 2 Compliance Validator
    
    ### Overview
    This system validates healthcare data exchanges against HIPAA and CFR Part 2 regulations
    using semantic reasoning and explainable AI. All compliance results are logged on a
    blockchain for immutable audit trails.
    
    ### Features
    
    #### 1. **Knowledge Graph & Semantic Reasoning**
    - RDF-based ontology for healthcare compliance
    - SPARQL queries for regulatory rule matching
    - Automatic violation detection
    
    #### 2. **Explainability**
    - Human-readable violation explanations
    - Regulatory references and citations
    - Remediation guidance
    
    #### 3. **Blockchain Logging**
    - Immutable transaction records
    - Ganache local Ethereum integration
    - Audit trail generation
    
    #### 4. **Compliance Rules**
    - **CFR Part 2 §2.13**: Substance abuse data requires explicit consent
    - **HIPAA §164.502**: All PHI requires authorization
    - **HIPAA §164.504**: Psychotherapy notes have special protections
    - **HIPAA §164.521**: HIV/AIDS information requires specific authorization
    
    ### Data Types
    - 🔴 **substance_abuse**: Highly sensitive CFR Part 2 protected
    - 🔴 **mental_health**: HIPAA psychotherapy notes
    - 🔴 **hiv_status**: HIPAA sensitive category
    - 🟡 **general_health**: HIPAA protected
    - 🟡 **claim_data**: Insurance billing data
    
    ### Regulatory Framework
    
    **HIPAA** (Health Insurance Portability and Accountability Act)
    - Part of Public Law 104-191
    - Protects patient privacy
    - Requires explicit authorization for information use
    
    **CFR Part 2** (42 CFR Part 2)
    - Federal confidentiality law for substance abuse treatment
    - More stringent than HIPAA
    - Requires affirmative consent before disclosure
    
    ### Architecture
    
    ```
    Data Input → Semantic Engine → Compliance Check → Explainer → Blockchain Log
    ```
    
    ### Technologies Used
    - **Python 3.10+**
    - **RDFLib**: RDF/OWL ontology management
    - **Streamlit**: Interactive web dashboard
    - **Web3.py**: Blockchain integration
    - **Ganache**: Local Ethereum test network
    
    ### For More Information
    - [HIPAA Privacy Rule](https://www.hhs.gov/hipaa/index.html)
    - [42 CFR Part 2](https://www.ecfr.gov/current/title-42/part-2)
    - [RDFLib Documentation](https://rdflib.readthedocs.io/)
    """)

if __name__ == "__main__":
    pass
