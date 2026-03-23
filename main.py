#!/usr/bin/env python3
"""
Main Entry Point for Healthcare Compliance Validator

This script demonstrates the complete workflow:
1. Load healthcare ontology
2. Load sample claims data
3. Validate compliance
4. Generate explanations
5. Log to blockchain
"""

import json
from pathlib import Path
from kg.ontology import get_ontology_graph, save_ontology
from reasoner.semantic_engine import ComplianceValidator
from reasoner.explainer import ExplanabilityEngine
from blockchain.blockchain_logger import BlockchainLogger


def load_sample_claims(data_path: str = "data/sample_claims.json"):
    """Load sample claims data."""
    with open(data_path, 'r') as f:
        data = json.load(f)
    return data.get("claims_batch_001", [])


def main():
    """Main execution flow."""
    
    print("\n" + "="*80)
    print("🏥 HEALTHCARE COMPLIANCE VALIDATOR - PROTOTYPE DEMONSTRATION")
    print("="*80 + "\n")
    
    # ========================================================================
    # COMPONENT INITIALIZATION
    # ========================================================================
    
    print("[1/5] Initializing components...")
    
    # Load ontology
    ontology_graph = get_ontology_graph()
    print("  ✓ Knowledge graph loaded")
    
    # Save ontology for reference
    ontology_path = Path("kg/compliance_ontology.ttl")
    save_ontology(str(ontology_path))
    print(f"  ✓ Ontology saved to {ontology_path}")
    
    # Initialize validator and explainer
    validator = ComplianceValidator(ontology_graph)
    explainer = ExplanabilityEngine()
    blockchain_logger = BlockchainLogger()
    print("  ✓ Validator, Explainer, and Blockchain Logger initialized\n")
    
    # ========================================================================
    # DATA LOADING
    # ========================================================================
    
    print("[2/5] Loading sample claims data...")
    
    try:
        claims = load_sample_claims()
        print(f"  ✓ Loaded {len(claims)} claims\n")
    except FileNotFoundError:
        print("  ✗ Error: sample_claims.json not found!")
        return
    
    # ========================================================================
    # BATCH COMPLIANCE VALIDATION
    # ========================================================================
    
    print("[3/5] Running batch compliance validation...")
    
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
    
    # Validate
    batch_result = validator.validate_batch(transfers)
    
    print(f"  ✓ Validation complete")
    print(f"    - Total transfers: {batch_result['total_transfers']}")
    print(f"    - Compliant: {batch_result['compliant']}")
    print(f"    - Non-compliant: {batch_result['non_compliant']}")
    print(f"    - Violations found: {batch_result['total_violations']}")
    print(f"    - Compliance rate: {batch_result['compliance_rate']:.1f}%\n")
    
    # ========================================================================
    # EXPLAINABILITY
    # ========================================================================
    
    print("[4/5] Generating explanations and logging to blockchain...")
    
    # Log each result and show explanations
    for result in batch_result['results']:
        # Log to blockchain
        tx_record = blockchain_logger.log_compliance_result(result)
        
        # Generate explanation
        if not result['is_compliant']:
            print(f"\n  Patient {result['patient_id']} - Non-Compliant")
            print(f"  Data Type: {result['data_type']}")
            print(f"  Violations: {len(result['violations'])}")
            for v in result['violations']:
                print(f"    - {v.get('rule_id')}: {v.get('severity')}")
                print(f"      {v.get('description')}")
    
    print(f"\n  ✓ Logged {len(batch_result['results'])} results to blockchain\n")
    
    # ========================================================================
    # BATCH REPORT AND AUDIT
    # ========================================================================
    
    print("[5/5] Generating audit report...")
    
    audit_report = blockchain_logger.generate_audit_report()
    
    print(f"  ✓ Audit report generated")
    print(f"    - Compliance rate: {audit_report['summary']['compliance_rate']:.1f}%")
    print(f"    - Critical violations: {audit_report['severity_breakdown']['CRITICAL']}")
    print(f"    - High violations: {audit_report['severity_breakdown']['HIGH']}")
    print(f"    - Medium violations: {audit_report['severity_breakdown']['MEDIUM']}")
    print(f"    - Low violations: {audit_report['severity_breakdown']['LOW']}\n")
    
    # ========================================================================
    # EXPORT RESULTS
    # ========================================================================
    
    print("[EXPORT] Saving results...")
    
    # Export transaction log
    blockchain_logger.export_transaction_log_json("data/blockchain_log.json")
    print("  ✓ Blockchain log saved")
    
    # Export audit report
    with open("data/audit_report.json", 'w') as f:
        json.dump(audit_report, f, indent=2, default=str)
    print("  ✓ Audit report saved")
    
    # Export batch results
    with open("data/batch_validation_results.json", 'w') as f:
        json.dump(batch_result, f, indent=2, default=str)
    print("  ✓ Batch validation results saved")
    
    # ========================================================================
    # DETAILED VIOLATION REPORT
    # ========================================================================
    
    print("\n" + "="*80)
    print("📋 DETAILED VIOLATION REPORT")
    print("="*80 + "\n")
    
    violation_count = 0
    for result in batch_result['results']:
        if not result['is_compliant']:
            violation_count += 1
            print(f"\n--- Violation #{violation_count} ---")
            print(f"Patient ID: {result['patient_id']}")
            print(f"Data Type: {result['data_type']}")
            print(f"Transfer: {result['sender_org']} → {result['receiver_org']}")
            print(f"Consent: {'YES ✓' if result['has_consent'] else 'NO ✗'}")
            print(f"\nViolations ({len(result['violations'])}):")
            
            for v in result['violations']:
                print(f"\n  Rule: {v.get('rule_id')}")
                print(f"  Severity: {v.get('severity')}")
                print(f"  Regulation: {v.get('regulation')}")
                print(f"  Issue: {v.get('description')}")
                print(f"  Remediation: {v.get('remediation')}")
    
    # ========================================================================
    # DASHBOARD LAUNCH
    # ========================================================================
    
    print("\n" + "="*80)
    print("🎬 TO LAUNCH THE INTERACTIVE DASHBOARD:")
    print("="*80)
    print("\nRun: streamlit run app/dashboard.py\n")
    print("="*80 + "\n")
    
    # Summary
    print("✅ Prototype demonstration complete!")
    print(f"\nGenerated Files:")
    print(f"  • kg/compliance_ontology.ttl")
    print(f"  • data/blockchain_log.json")
    print(f"  • data/audit_report.json")
    print(f"  • data/batch_validation_results.json")
    print()


if __name__ == "__main__":
    main()
