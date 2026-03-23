"""
Healthcare Compliance Ontology Module

Defines the RDF ontology for healthcare data, HIPAA, and CFR Part 2 compliance.
"""

from rdflib import Graph, Namespace, RDF, RDFS, URIRef, Literal
from rdflib.namespace import XSD

# Create a graph for the ontology
ontology_graph = Graph()

# Define namespaces
HCO = Namespace("http://healthcare-compliance.org/ontology/")
HIPAA = Namespace("http://healthcare-compliance.org/hipaa/")
CFR2 = Namespace("http://healthcare-compliance.org/cfr-part-2/")
DATA = Namespace("http://healthcare-compliance.org/data/")

# Bind namespaces
ontology_graph.bind("hco", HCO)
ontology_graph.bind("hipaa", HIPAA)
ontology_graph.bind("cfr2", CFR2)
ontology_graph.bind("data", DATA)
ontology_graph.bind("rdf", RDF)
ontology_graph.bind("rdfs", RDFS)

# ============================================================================
# CLASS DEFINITIONS
# ============================================================================

# Patient Class
ontology_graph.add((HCO.Patient, RDF.type, RDFS.Class))
ontology_graph.add((HCO.Patient, RDFS.label, Literal("Patient")))
ontology_graph.add((HCO.Patient, RDFS.comment, Literal("Represents a patient in the healthcare system")))

# DataType Class
ontology_graph.add((HCO.DataType, RDF.type, RDFS.Class))
ontology_graph.add((HCO.DataType, RDFS.label, Literal("Data Type")))
ontology_graph.add((HCO.DataType, RDFS.comment, Literal("Types of healthcare data (e.g., substance_abuse, mental_health, general_health)")))

# Specific DataType Instances
data_types = [
    ("substance_abuse", "Substance Abuse Treatment Data", 
     "Highly sensitive data related to substance abuse treatment (CFR Part 2 protected)"),
    ("mental_health", "Mental Health Data", 
     "Mental health and psychiatric treatment data (HIPAA sensitive)"),
    ("hiv_status", "HIV/AIDS Status", 
     "HIV/AIDS status and treatment data (HIPAA sensitive)"),
    ("general_health", "General Health Data", 
     "General health information and medical history (HIPAA protected)"),
    ("claim_data", "Insurance Claim Data", 
     "Insurance claim and billing data")
]

for data_type_id, label, comment in data_types:
    dt_uri = DATA[data_type_id]
    ontology_graph.add((dt_uri, RDF.type, HCO.DataType))
    ontology_graph.add((dt_uri, RDFS.label, Literal(label)))
    ontology_graph.add((dt_uri, RDFS.comment, Literal(comment)))

# Consent Class
ontology_graph.add((HCO.Consent, RDF.type, RDFS.Class))
ontology_graph.add((HCO.Consent, RDFS.label, Literal("Consent")))
ontology_graph.add((HCO.Consent, RDFS.comment, Literal("Represents patient consent for data sharing")))

# Organization Class
ontology_graph.add((HCO.Organization, RDF.type, RDFS.Class))
ontology_graph.add((HCO.Organization, RDFS.label, Literal("Organization")))
ontology_graph.add((HCO.Organization, RDFS.comment, Literal("Healthcare organization or data handler")))

# Compliance Status Class
ontology_graph.add((HCO.ComplianceStatus, RDF.type, RDFS.Class))
ontology_graph.add((HCO.ComplianceStatus, RDFS.label, Literal("Compliance Status")))
ontology_graph.add((HCO.ComplianceStatus, RDFS.comment, Literal("Result of compliance validation")))

# Violation Class
ontology_graph.add((HCO.Violation, RDF.type, RDFS.Class))
ontology_graph.add((HCO.Violation, RDFS.label, Literal("Violation")))
ontology_graph.add((HCO.Violation, RDFS.comment, Literal("Represents a compliance violation")))

# ============================================================================
# PROPERTY DEFINITIONS
# ============================================================================

# hasPatientID - relates a transfer to a patient
ontology_graph.add((HCO.hasPatientID, RDF.type, RDF.Property))
ontology_graph.add((HCO.hasPatientID, RDFS.domain, HCO.DataTransfer))
ontology_graph.add((HCO.hasPatientID, RDFS.range, RDFS.Literal))

# hasDataType - relates a transfer to data type
ontology_graph.add((HCO.hasDataType, RDF.type, RDF.Property))
ontology_graph.add((HCO.hasDataType, RDFS.domain, HCO.DataTransfer))
ontology_graph.add((HCO.hasDataType, RDFS.range, HCO.DataType))

# hasConsent - represents if patient consented
ontology_graph.add((HCO.hasConsent, RDF.type, RDF.Property))
ontology_graph.add((HCO.hasConsent, RDFS.domain, HCO.DataTransfer))
ontology_graph.add((HCO.hasConsent, RDFS.range, XSD.boolean))

# sentBy - organization sending data
ontology_graph.add((HCO.sentBy, RDF.type, RDF.Property))
ontology_graph.add((HCO.sentBy, RDFS.domain, HCO.DataTransfer))
ontology_graph.add((HCO.sentBy, RDFS.range, HCO.Organization))

# receivedBy - organization receiving data
ontology_graph.add((HCO.receivedBy, RDF.type, RDF.Property))
ontology_graph.add((HCO.receivedBy, RDFS.domain, HCO.DataTransfer))
ontology_graph.add((HCO.receivedBy, RDFS.range, HCO.Organization))

# isCompliant - compliance status of a transfer
ontology_graph.add((HCO.isCompliant, RDF.type, RDF.Property))
ontology_graph.add((HCO.isCompliant, RDFS.domain, HCO.DataTransfer))
ontology_graph.add((HCO.isCompliant, RDFS.range, XSD.boolean))

# violationReason - reason for non-compliance
ontology_graph.add((HCO.violationReason, RDF.type, RDF.Property))
ontology_graph.add((HCO.violationReason, RDFS.domain, HCO.Violation))
ontology_graph.add((HCO.violationReason, RDFS.range, RDFS.Literal))

# regulationType - type of regulation violated
ontology_graph.add((HCO.regulationType, RDF.type, RDF.Property))
ontology_graph.add((HCO.regulationType, RDFS.domain, HCO.Violation))
ontology_graph.add((HCO.regulationType, RDFS.range, RDFS.Literal))

# ============================================================================
# DATA TRANSFER CLASS
# ============================================================================

ontology_graph.add((HCO.DataTransfer, RDF.type, RDFS.Class))
ontology_graph.add((HCO.DataTransfer, RDFS.label, Literal("Data Transfer")))
ontology_graph.add((HCO.DataTransfer, RDFS.comment, Literal("Represents a healthcare data transfer/exchange transaction")))

# ============================================================================
# COMPLIANCE RULES (as RDF statements and SPARQL queries)
# ============================================================================

# Rule 1: CFR Part 2 - Substance Abuse Data requires explicit consent
rule1_comment = (
    "CFR Part 2 Rule: Substance abuse treatment data (DATA/substance_abuse) "
    "CANNOT be shared without explicit patient consent. Violation of 42 CFR Part 2.13"
)
ontology_graph.add((HIPAA.CFRPart2_SubstanceAbuse, RDF.type, HCO.ComplianceRule))
ontology_graph.add((HIPAA.CFRPart2_SubstanceAbuse, RDFS.comment, Literal(rule1_comment)))

# Rule 2: HIPAA - All PHI requires consent for secondary use
rule2_comment = (
    "HIPAA Rule: Protected Health Information (PHI) can only be shared with explicit consent. "
    "Violation of 45 CFR §164.502"
)
ontology_graph.add((HIPAA.PrivacyRule_PHISharing, RDF.type, HCO.ComplianceRule))
ontology_graph.add((HIPAA.PrivacyRule_PHISharing, RDFS.comment, Literal(rule2_comment)))

# Rule 3: Mental Health Data Protection (same as substance abuse)
rule3_comment = (
    "HIPAA Psychological Rule: Mental health and psychiatric data requires explicit consent. "
    "Violation of 45 CFR §164.501"
)
ontology_graph.add((HIPAA.MentalHealth_Protection, RDF.type, HCO.ComplianceRule))
ontology_graph.add((HIPAA.MentalHealth_Protection, RDFS.comment, Literal(rule3_comment)))


def get_ontology_graph():
    """Return the ontology graph."""
    return ontology_graph


def get_namespaces():
    """Return the namespaces dictionary."""
    return {
        "HCO": HCO,
        "HIPAA": HIPAA,
        "CFR2": CFR2,
        "DATA": DATA,
    }


def save_ontology(filepath):
    """Save the ontology graph to a Turtle file."""
    ontology_graph.serialize(destination=filepath, format="turtle")
    print(f"Ontology saved to {filepath}")


def load_ontology(filepath):
    """Load the ontology graph from a Turtle file."""
    g = Graph()
    g.parse(filepath, format="turtle")
    return g
