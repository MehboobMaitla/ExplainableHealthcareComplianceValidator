"""
Explainability Module

Converts compliance violations into human-readable explanations for stakeholders.
Generates clear, actionable messages based on regulatory references.
"""

from typing import Dict, List, Any
from datetime import datetime


class ExplanabilityEngine:
    """Generates human-readable explanations for compliance violations."""
    
    # Mapping of regulation types to human-readable descriptions
    REGULATION_DESCRIPTIONS = {
        "CFR_Part_2_Substance_Abuse": {
            "title": "42 CFR Part 2 - Substance Abuse Treatment Records",
            "authority": "Confidentiality of Alcohol and Drug Abuse Patient Records",
            "summary": "Federal law protecting substance abuse treatment information",
        },
        "HIPAA_Privacy_Rule": {
            "title": "45 CFR §164.502 - HIPAA Privacy Rule",
            "authority": "Health Insurance Portability and Accountability Act",
            "summary": "Federal privacy law protecting all Protected Health Information",
        },
        "HIPAA_Mental_Health": {
            "title": "45 CFR §164.504(g) - Psychotherapy Notes",
            "authority": "HIPAA Psychotherapy Notes Protection",
            "summary": "Special protection for mental health and psychiatric records",
        },
        "HIPAA_HIV": {
            "title": "45 CFR §164.521 - HIV/AIDS Status",
            "authority": "HIPAA Sensitive Health Information",
            "summary": "Special protection for HIV/AIDS status and treatment information",
        },
    }
    
    def __init__(self):
        """Initialize the explainability engine."""
        pass
    
    def explain_single_violation(self, violation: Dict[str, Any]) -> str:
        """
        Generate a human-readable explanation for a single violation.
        
        Args:
            violation: Violation dictionary from compliance validation
        
        Returns:
            Human-readable explanation string
        """
        
        rule_id = violation.get("rule_id", "UNKNOWN")
        violation_type = violation.get("violation_type", "UNKNOWN")
        description = violation.get("description", "Unknown violation")
        regulation = violation.get("regulation", "Unknown")
        data_involved = violation.get("data_involved", "Unspecified data")
        remediation = violation.get("remediation", "Unknown remediation")
        severity = violation.get("severity", "MEDIUM")
        
        explanation = f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║ 🚨 COMPLIANCE VIOLATION DETECTED
╠══════════════════════════════════════════════════════════════════════════════╣
║ Severity: {severity.ljust(70)}║
║ Rule: {rule_id.ljust(75)}║
║ Type: {violation_type.ljust(74)}║
║ Regulation Code: {regulation.ljust(68)}║
╠══════════════════════════════════════════════════════════════════════════════╣
║ Violation Details:
║ {self._wrap_text(description, 76)}
║
║ Data Category Affected:
║ {self._wrap_text(data_involved, 76)}
║
║ Required Remediation:
║ {self._wrap_text(remediation, 76)}
║
╚══════════════════════════════════════════════════════════════════════════════╝
"""
        return explanation
    
    def explain_compliance_result(self, result: Dict[str, Any]) -> str:
        """
        Generate a comprehensive explanation for a compliance validation result.
        
        Args:
            result: Compliance validation result from SemanticReasoningEngine
        
        Returns:
            Multi-part explanation string
        """
        
        patient_id = result.get("patient_id", "Unknown")
        data_type = result.get("data_type", "Unknown").replace("_", " ").title()
        is_compliant = result.get("is_compliant", True)
        violations = result.get("violations", [])
        rules_checked = result.get("rules_checked", [])
        
        status = "✅ COMPLIANT" if is_compliant else "❌ NON-COMPLIANT"
        
        explanation = f"""
{'='*80}
COMPLIANCE VALIDATION REPORT
{'='*80}

Patient ID: {patient_id}
Data Type: {data_type}
Status: {status}
Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

{'-'*80}
TRANSFER DETAILS:
{'-'*80}
Sender Organization: {result.get('sender_org', 'Unknown')}
Receiver Organization: {result.get('receiver_org', 'Unknown')}
Patient Consent: {'YES ✓' if result.get('has_consent') else 'NO ✗'}

{'-'*80}
RULES EVALUATED:
{'-'*80}
"""
        
        for rule in rules_checked:
            explanation += f"  • {rule.replace('_', ' ').title()}\n"
        
        if violations:
            explanation += f"\n{'-'*80}\nVIOLATIONS FOUND ({len(violations)}):\n{'-'*80}\n"
            for i, violation in enumerate(violations, 1):
                rule = violation.get("rule_id", "UNKNOWN")
                severity = violation.get("severity", "MEDIUM")
                desc = violation.get("description", "No description")
                regulation = violation.get("regulation", "Unknown")
                
                explanation += f"""
Violation #{i}:
  Rule: {rule}
  Severity: {severity}
  Regulation: {regulation}
  Issue: {desc}
"""
                if "remediation" in violation:
                    explanation += f"  Remediation: {violation['remediation']}\n"
        else:
            explanation += "\nNo violations detected. ✓\n"
        
        explanation += f"\n{'='*80}\n"
        
        return explanation
    
    def explain_batch_results(self, batch_result: Dict[str, Any]) -> str:
        """
        Generate summary explanation for batch validation results.
        
        Args:
            batch_result: Batch validation results
        
        Returns:
            Summary explanation string
        """
        
        total = batch_result.get("total_transfers", 0)
        compliant = batch_result.get("compliant", 0)
        non_compliant = batch_result.get("non_compliant", 0)
        total_violations = batch_result.get("total_violations", 0)
        compliance_rate = batch_result.get("compliance_rate", 0)
        
        explanation = f"""
{'='*80}
BATCH COMPLIANCE VALIDATION SUMMARY
{'='*80}

Processing Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

{'-'*80}
STATISTICS:
{'-'*80}
Total Transfers Analyzed: {total}
Compliant Transfers: {compliant} ({compliant/total*100:.1f}%)
Non-Compliant Transfers: {non_compliant} ({non_compliant/total*100:.1f}%)
Total Violations Found: {total_violations}
Overall Compliance Rate: {compliance_rate:.1f}%

{'-'*80}
SEVERITY BREAKDOWN:
{'-'*80}
"""
        
        # Count violations by severity
        severity_counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
        for result in batch_result.get("results", []):
            for violation in result.get("violations", []):
                severity = violation.get("severity", "MEDIUM")
                if severity in severity_counts:
                    severity_counts[severity] += 1
        
        for severity in ["CRITICAL", "HIGH", "MEDIUM", "LOW"]:
            count = severity_counts[severity]
            if count > 0:
                icon = "🔴" if severity == "CRITICAL" else "🟠" if severity == "HIGH" else "🟡" if severity == "MEDIUM" else "🟢"
                explanation += f"{icon} {severity}: {count} violation(s)\n"
        
        explanation += f"\n{'='*80}\n"
        
        # Show critical violations
        critical_violations = []
        for result in batch_result.get("results", []):
            for violation in result.get("violations", []):
                if violation.get("severity") == "CRITICAL":
                    critical_violations.append({
                        "patient_id": result.get("patient_id"),
                        "violation": violation
                    })
        
        if critical_violations:
            explanation += f"\n🚨 CRITICAL VIOLATIONS REQUIRING IMMEDIATE ACTION:\n{'='*80}\n"
            for item in critical_violations:
                explanation += f"Patient: {item['patient_id']}\n"
                explanation += f"  Rule: {item['violation'].get('rule_id')}\n"
                explanation += f"  Issue: {item['violation'].get('description')}\n"
                explanation += f"  Regulation: {item['violation'].get('regulation')}\n\n"
        
        return explanation
    
    def _wrap_text(self, text: str, width: int) -> str:
        """
        Wrap text to a specific width with proper indentation.
        
        Args:
            text: Text to wrap
            width: Maximum line width
        
        Returns:
            Wrapped text
        """
        words = text.split()
        lines = []
        current_line = ""
        
        for word in words:
            if len(current_line) + len(word) + 1 <= width:
                if current_line:
                    current_line += " " + word
                else:
                    current_line = word
            else:
                if current_line:
                    lines.append(current_line)
                current_line = word
        
        if current_line:
            lines.append(current_line)
        
        # Indent subsequent lines and join with newline + ║
        return ("║ \n║ ").join(lines) + " ║"
    
    def generate_json_explanation(self, result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Generate a structured JSON explanation of validation results.
        
        Args:
            result: Compliance validation result
        
        Returns:
            Structured JSON explanation
        """
        
        json_explanation = {
            "timestamp": datetime.now().isoformat(),
            "patient_id": result.get("patient_id"),
            "data_type": result.get("data_type"),
            "is_compliant": result.get("is_compliant"),
            "compliance_status": "COMPLIANT ✓" if result.get("is_compliant") else "NON-COMPLIANT ✗",
            "transfer_details": {
                "sender": result.get("sender_org"),
                "receiver": result.get("receiver_org"),
                "consent_obtained": result.get("has_consent"),
            },
            "rules_evaluated": result.get("rules_checked", []),
            "violations": [
                {
                    "rule_id": v.get("rule_id"),
                    "type": v.get("violation_type"),
                    "severity": v.get("severity"),
                    "description": v.get("description"),
                    "regulation": v.get("regulation"),
                    "remediation": v.get("remediation"),
                } for v in result.get("violations", [])
            ],
            "violation_count": len(result.get("violations", [])),
        }
        
        return json_explanation


# Severity levels for violations
SEVERITY_LEVELS = {
    "CRITICAL": {
        "level": 4,
        "icon": "🔴",
        "description": "Immediate compliance breach requiring urgent remediation"
    },
    "HIGH": {
        "level": 3,
        "icon": "🟠",
        "description": "Significant compliance concern affecting data privacy"
    },
    "MEDIUM": {
        "level": 2,
        "icon": "🟡",
        "description": "Compliance concern requiring attention"
    },
    "LOW": {
        "level": 1,
        "icon": "🟢",
        "description": "Minor compliance issue for documentation"
    },
}
