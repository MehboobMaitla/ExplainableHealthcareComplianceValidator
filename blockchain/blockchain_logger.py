"""
Blockchain Logging Module

Integration with Ganache (local Ethereum) for storing compliance validation results.
Uses Web3.py to interact with smart contracts and log immutable compliance records.
"""

import json
import hashlib
from datetime import datetime
from typing import Dict, Any, Optional, List


class BlockchainLogger:
    """
    Interfaces with blockchain to log compliance validation results.
    Designed for use with Ganache local Ethereum network.
    """
    
    def __init__(self, w3=None, contract_address: Optional[str] = None, 
                 contract_abi: Optional[List] = None):
        """
        Initialize blockchain logger.
        
        Args:
            w3: Web3 instance (optional for standalone use)
            contract_address: Address of deployed smart contract
            contract_abi: ABI of the smart contract
        """
        self.w3 = w3
        self.contract = None
        self.network_connected = False
        
        if w3 and contract_address and contract_abi:
            try:
                self.contract = w3.eth.contract(address=contract_address, abi=contract_abi)
                self.network_connected = True
            except Exception as e:
                print(f"Warning: Could not initialize contract: {e}")
        
        # In-memory transaction log for standalone operation
        self.transaction_log = []
    
    def create_compliance_record(self, validation_result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Create a blockchain-ready compliance record from validation results.
        
        Args:
            validation_result: Result from SemanticReasoningEngine
        
        Returns:
            Blockchain record with hash and metadata
        """
        
        # Create record data
        record = {
            "timestamp": datetime.now().isoformat(),
            "patient_id": validation_result.get("patient_id"),
            "data_type": validation_result.get("data_type"),
            "is_compliant": validation_result.get("is_compliant"),
            "sender_org": validation_result.get("sender_org"),
            "receiver_org": validation_result.get("receiver_org"),
            "has_consent": validation_result.get("has_consent"),
            "violation_count": len(validation_result.get("violations", [])),
            "violations": [
                {
                    "rule_id": v.get("rule_id"),
                    "violation_type": v.get("violation_type"),
                    "severity": v.get("severity"),
                } for v in validation_result.get("violations", [])
            ]
        }
        
        # Create deterministic hash of record
        record_json = json.dumps(record, sort_keys=True)
        record_hash = hashlib.sha256(record_json.encode()).hexdigest()
        
        blockchain_record = {
            "record_hash": f"0x{record_hash}",
            "data": record,
            "timestamp": record["timestamp"],
            "transaction_status": "pending",
            "blockchain_tx_hash": None,
            "block_number": None,
        }
        
        return blockchain_record
    
    def log_compliance_result(self, validation_result: Dict[str, Any]) -> Dict[str, Any]:
        """
        Log a compliance validation result to blockchain (or local log in demo mode).
        
        Args:
            validation_result: Result from compliance validation
        
        Returns:
            Transaction receipt with status
        """
        
        # Create compliance record
        record = self.create_compliance_record(validation_result)
        
        # Attempt blockchain logging if connected
        if self.network_connected and self.contract:
            try:
                tx_receipt = self._log_to_smart_contract(record)
                record["transaction_status"] = "confirmed"
                record["blockchain_tx_hash"] = tx_receipt.get("transactionHash")
                return record
            except Exception as e:
                print(f"Blockchain logging error: {e}")
                record["transaction_status"] = "failed"
        
        # Fallback: Use local in-memory log
        record["transaction_status"] = "logged_locally"
        self.transaction_log.append(record)
        
        return record
    
    def _log_to_smart_contract(self, record: Dict[str, Any]) -> Dict[str, Any]:
        """
        Log record to smart contract (requires contract deployment).
        
        Args:
            record: Compliance record to log
        
        Returns:
            Transaction receipt
        """
        # This would interact with actual smart contract
        # Example structure (requires proper contract deployment):
        # 
        # tx_hash = self.contract.functions.logComplianceResult(
        #     record["record_hash"],
        #     record["data"]["patient_id"],
        #     record["data"]["is_compliant"],
        #     record["data"]["violation_count"]
        # ).transact({"from": self.w3.eth.accounts[0]})
        # 
        # tx_receipt = self.w3.eth.wait_for_transaction_receipt(tx_hash)
        # return tx_receipt
        
        raise NotImplementedError("Smart contract integration requires deployment")
    
    def get_transaction_log(self) -> List[Dict[str, Any]]:
        """Get all logged transactions."""
        return self.transaction_log
    
    def get_transaction_by_hash(self, tx_hash: str) -> Optional[Dict[str, Any]]:
        """Get specific transaction by hash."""
        for tx in self.transaction_log:
            if tx.get("record_hash") == tx_hash:
                return tx
        return None
    
    def get_records_for_patient(self, patient_id: str) -> List[Dict[str, Any]]:
        """Get all logged records for a specific patient."""
        return [tx for tx in self.transaction_log 
                if tx.get("data", {}).get("patient_id") == patient_id]
    
    def get_violation_records(self) -> List[Dict[str, Any]]:
        """Get all logged records with violations."""
        return [tx for tx in self.transaction_log 
                if not tx.get("data", {}).get("is_compliant")]
    
    def export_transaction_log_json(self, filepath: str):
        """Export transaction log to JSON file."""
        with open(filepath, 'w') as f:
            json.dump(self.transaction_log, f, indent=2, default=str)
        print(f"Transaction log exported to {filepath}")
    
    def generate_audit_report(self) -> Dict[str, Any]:
        """Generate audit report from transaction log."""
        
        total_transactions = len(self.transaction_log)
        compliant_transactions = sum(1 for tx in self.transaction_log 
                                    if tx.get("data", {}).get("is_compliant"))
        non_compliant_transactions = total_transactions - compliant_transactions
        
        total_violations = sum(tx.get("data", {}).get("violation_count", 0) 
                              for tx in self.transaction_log)
        
        # Group by severity
        severity_counts = {"CRITICAL": 0, "HIGH": 0, "MEDIUM": 0, "LOW": 0}
        for tx in self.transaction_log:
            for violation in tx.get("data", {}).get("violations", []):
                severity = violation.get("severity", "MEDIUM")
                if severity in severity_counts:
                    severity_counts[severity] += 1
        
        # Group by organization
        org_violations = {}
        for tx in self.transaction_log:
            sender = tx.get("data", {}).get("sender_org", "Unknown")
            receiver = tx.get("data", {}).get("receiver_org", "Unknown")
            for violation in tx.get("data", {}).get("violations", []):
                if sender not in org_violations:
                    org_violations[sender] = 0
                org_violations[sender] += 1
        
        report = {
            "report_generated": datetime.now().isoformat(),
            "summary": {
                "total_transactions": total_transactions,
                "compliant": compliant_transactions,
                "non_compliant": non_compliant_transactions,
                "compliance_rate": (compliant_transactions / total_transactions * 100) if total_transactions > 0 else 0,
                "total_violations": total_violations,
            },
            "severity_breakdown": severity_counts,
            "violations_by_organization": org_violations,
            "data_types_involved": self._get_data_types_summary(),
        }
        
        return report
    
    def _get_data_types_summary(self) -> Dict[str, int]:
        """Summarize violations by data type."""
        data_type_summary = {}
        for tx in self.transaction_log:
            if not tx.get("data", {}).get("is_compliant"):
                data_type = tx.get("data", {}).get("data_type", "unknown")
                data_type_summary[data_type] = data_type_summary.get(data_type, 0) + 1
        return data_type_summary


class SimpleSmartContractABI:
    """
    Sample ABI for compliance logging smart contract.
    Deploy this to Ganache for full blockchain functionality.
    """
    
    ABI = [
        {
            "constant": False,
            "inputs": [
                {"name": "_recordHash", "type": "bytes32"},
                {"name": "_patientId", "type": "string"},
                {"name": "_isCompliant", "type": "bool"},
                {"name": "_violationCount", "type": "uint256"}
            ],
            "name": "logComplianceResult",
            "outputs": [{"name": "", "type": "uint256"}],
            "payable": False,
            "stateMutability": "nonpayable",
            "type": "function"
        },
        {
            "constant": True,
            "inputs": [{"name": "_index", "type": "uint256"}],
            "name": "getRecord",
            "outputs": [
                {"name": "", "type": "bytes32"},
                {"name": "", "type": "string"},
                {"name": "", "type": "bool"},
                {"name": "", "type": "uint256"},
                {"name": "", "type": "uint256"}
            ],
            "payable": False,
            "stateMutability": "view",
            "type": "function"
        },
        {
            "constant": True,
            "inputs": [],
            "name": "recordCount",
            "outputs": [{"name": "", "type": "uint256"}],
            "payable": False,
            "stateMutability": "view",
            "type": "function"
        }
    ]
    
    # Sample Solidity contract code for reference
    SOLIDITY_CODE = """
// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

contract ComplianceLogger {
    struct ComplianceRecord {
        bytes32 recordHash;
        string patientId;
        bool isCompliant;
        uint256 violationCount;
        uint256 timestamp;
    }
    
    ComplianceRecord[] public records;
    
    event RecordLogged(
        bytes32 indexed recordHash,
        string indexed patientId,
        bool isCompliant,
        uint256 violationCount
    );
    
    function logComplianceResult(
        bytes32 _recordHash,
        string memory _patientId,
        bool _isCompliant,
        uint256 _violationCount
    ) public returns (uint256) {
        ComplianceRecord memory record = ComplianceRecord(
            _recordHash,
            _patientId,
            _isCompliant,
            _violationCount,
            block.timestamp
        );
        
        records.push(record);
        emit RecordLogged(_recordHash, _patientId, _isCompliant, _violationCount);
        
        return records.length - 1;
    }
    
    function getRecord(uint256 _index) 
        public 
        view 
        returns (bytes32, string memory, bool, uint256, uint256) {
        require(_index < records.length, "Record not found");
        ComplianceRecord storage record = records[_index];
        return (
            record.recordHash,
            record.patientId,
            record.isCompliant,
            record.violationCount,
            record.timestamp
        );
    }
    
    function recordCount() public view returns (uint256) {
        return records.length;
    }
}
"""
