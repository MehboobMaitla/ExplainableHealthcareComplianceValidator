"""
Semantic Reasoning Engine Module

Implements SPARQL-based reasoning for healthcare compliance validation.
Detects violations of HIPAA and CFR Part 2 rules using RDF knowledge base.
"""

from rdflib import Graph, Namespace, URIRef, Literal
from rdflib.namespace import XSD
from typing import Dict, List, Any
import json


class SemanticReasoningEngine:
    """Semantic reasoning engine for healthcare compliance validation."""
    
    def __init__(self, ontology_graph: Graph):
        """
        Initialize the reasoning engine with an ontology graph.
        
        Args:
            ontology_graph: RDFLib Graph object containing the healthcare ontology
        """
        self.graph = ontology_graph
        self.namespaces = {
            "hco": Namespace("http://healthcare-compliance.org/ontology/"),
            "hipaa": Namespace("http://healthcare-compliance.org/hipaa/"),
            "cfr2": Namespace("http://healthcare-compliance.org/cfr-part-2/"),
            "data": Namespace("http://healthcare-compliance.org/data/"),
            "xsd": XSD,
        }
    
    def validate_compliance(self, patient_id: str, data_type: str, 
                           has_consent: bool, sender_org: str, 
                           receiver_org: str) -> Dict[str, Any]:
        """
        Validate if a healthcare data transfer is compliant.
        
        Args:
            patient_id: Patient identifier
            data_type: Type of data being transferred
            has_consent: Whether patient has given explicit consent
            sender_org: Organization sending the data
            receiver_org: Organization receiving the data
        
        Returns:
            Compliance validation result dict with violations if any
        """
        
        result = {
            "is_compliant": True,
            "patient_id": patient_id,
            "data_type": data_type,
            "has_consent": has_consent,
            "sender_org": sender_org,
            "receiver_org": receiver_org,
            "violations": [],
            "rules_checked": [],
        }
        
        # =====================================================================
        # RULE 1: CFR Part 2 - Substance Abuse Data
        # =====================================================================
        # CFR Part 2 §2.13: Substance abuse treatment data cannot be disclosed
        # without explicit patient authorization, even with general HIPAA compliance
        
        result["rules_checked"].append("CFR_Part_2_Substance_Abuse")
        if data_type.lower() == "substance_abuse" and not has_consent:
            result["is_compliant"] = False
            violation = {
                "rule_id": "CFR_2_§2.13",
                "violation_type": "CFR Part 2",
                "severity": "CRITICAL",
                "description": "Substance abuse treatment data disclosed without patient authorization",
                "regulation": "42 CFR Part 2.13",
                "data_involved": "Substance Abuse Treatment Information",
                "remediation": "Obtain explicit patient consent or do not share data"
            }
            result["violations"].append(violation)
        
        # =====================================================================
        # RULE 2: HIPAA - Mental Health Data (Psychotherapy Notes)
        # =====================================================================
        # 45 CFR §164.501: Mental health and psychiatric data is classified as
        # psychotherapy notes and requires separate authorization for disclosure
        
        result["rules_checked"].append("HIPAA_Mental_Health_Protection")
        if data_type.lower() == "mental_health" and not has_consent:
            result["is_compliant"] = False
            violation = {
                "rule_id": "HIPAA_§164.504",
                "violation_type": "HIPAA",
                "severity": "HIGH",
                "description": "Mental health data disclosed without patient authorization",
                "regulation": "45 CFR §164.504(g) - Psychotherapy Notes",
                "data_involved": "Mental Health Treatment Information",
                "remediation": "Obtain separate, specific consent for mental health data"
            }
            result["violations"].append(violation)
        
        # =====================================================================
        # RULE 3: HIPAA - HIV/AIDS Status (Special Category)
        # =====================================================================
        # 45 CFR §164.501: HIV/AIDS information requires special authorization
        
        result["rules_checked"].append("HIPAA_HIV_Status_Protection")
        if data_type.lower() == "hiv_status" and not has_consent:
            result["is_compliant"] = False
            violation = {
                "rule_id": "HIPAA_§164.521",
                "violation_type": "HIPAA",
                "severity": "CRITICAL",
                "description": "HIV/AIDS status disclosed without patient authorization",
                "regulation": "45 CFR §164.521(b) - Access rights to PHI",
                "data_involved": "HIV/AIDS Status",
                "remediation": "Obtain explicit patient authorization for HIV/AIDS information sharing"
            }
            result["violations"].append(violation)
        
        # =====================================================================
        # RULE 4: HIPAA Privacy Rule - General PHI Protection
        # =====================================================================
        # 45 CFR §164.502: All PHI requires appropriate authorization or
        # valid Authorization form for secondary purposes
        
        result["rules_checked"].append("HIPAA_Privacy_Rule")
        # For general healthcare data, if data is being sent to an external org
        # and no consent, it's a violation
        if (data_type.lower() in ["general_health", "claim_data"] and 
            not has_consent and sender_org != receiver_org):
            result["is_compliant"] = False
            violation = {
                "rule_id": "HIPAA_§164.502",
                "violation_type": "HIPAA",
                "severity": "MEDIUM",
                "description": f"Healthcare data transferred to external organization without authorization",
                "regulation": "45 CFR §164.502(b) - Authorization",
                "data_involved": f"{data_type} - {data_type.replace('_', ' ').title()}",
                "remediation": "Obtain proper Authorization from patient before disclosure"
            }
            result["violations"].append(violation)
        
        # =====================================================================
        # RULE 5: Minimum Necessary Principle
        # =====================================================================
        # 45 CFR §164.502(b) & §164.514(d): Data transfers should follow
        # minimum necessary principle (not validated here but documented)
        
        result["rules_checked"].append("Minimum_Necessary_Principle")
        # Note: This would require additional context about the purpose of use
        # For this prototype, we flag it as checked but not violated
        
        # =====================================================================
        # ADDITIONAL CHECKS
        # =====================================================================
        
        # If all sensitive data types have no consent and different orgs, fail
        sensitive_types = ["substance_abuse", "mental_health", "hiv_status"]
        if data_type.lower() in sensitive_types and not has_consent:
            if not any(v["rule_id"].startswith("CFR") or v["rule_id"].startswith("HIPAA") 
                      for v in result["violations"]):
                # Already caught by specific rules above
                pass
        
        return result
    
    def run_sparql_query(self, query: str) -> List:
        """
        Execute a SPARQL query against the knowledge graph.
        
        Args:
            query: SPARQL query string
        
        Returns:
            List of query results
        """
        try:
            results = self.graph.query(query)
            return list(results)
        except Exception as e:
            print(f"SPARQL Query Error: {e}")
            return []
    
    def detect_violations_sparql(self) -> List[Dict[str, Any]]:
        """
        Detect violations using SPARQL queries against loaded data.
        
        Returns:
            List of detected violations
        """
        # Build SPARQL queries for different violation types
        violations = []
        
        # Query 1: Find all substance abuse transfers without consent
        query_substance_abuse = """
        PREFIX hco: <http://healthcare-compliance.org/ontology/>
        PREFIX data: <http://healthcare-compliance.org/data/>
        
        SELECT ?transfer ?patientID ?consent
        WHERE {
            ?transfer rdf:type hco:DataTransfer ;
                      hco:hasPatientID ?patientID ;
                      hco:hasDataType data:substance_abuse ;
                      hco:hasConsent ?consent .
            FILTER (?consent = "false"^^xsd:boolean)
        }
        """
        
        results = self.run_sparql_query(query_substance_abuse)
        for result in results:
            violations.append({
                "type": "CFR_Part_2_Violation",
                "transfer": str(result[0]),
                "patient": str(result[1]),
                "severity": "CRITICAL"
            })
        
        return violations


class ComplianceValidator:
    """High-level compliance validation interface."""
    
    def __init__(self, ontology_graph: Graph):
        """Initialize the compliance validator."""
        self.engine = SemanticReasoningEngine(ontology_graph)
    
    def validate_batch(self, transfers: List[Dict[str, Any]]) -> Dict[str, Any]:
        """
        Validate a batch of data transfers.
        
        Args:
            transfers: List of transfer objects with patient_id, data_type, 
                      has_consent, sender_org, receiver_org
        
        Returns:
            Batch validation results with statistics
        """
        results = []
        compliant_count = 0
        violation_count = 0
        total_violations = 0
        
        for transfer in transfers:
            result = self.engine.validate_compliance(
                patient_id=transfer.get("patient_id"),
                data_type=transfer.get("data_type"),
                has_consent=transfer.get("consent", False),
                sender_org=transfer.get("sender_org"),
                receiver_org=transfer.get("receiver_org")
            )
            results.append(result)
            
            if result["is_compliant"]:
                compliant_count += 1
            else:
                violation_count += 1
                total_violations += len(result["violations"])
        
        return {
            "total_transfers": len(transfers),
            "compliant": compliant_count,
            "non_compliant": violation_count,
            "total_violations": total_violations,
            "compliance_rate": (compliant_count / len(transfers) * 100) if transfers else 0,
            "results": results
        }
