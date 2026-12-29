# FileGuard
Python-based file intergrity and threat monitoring system

FileGuard – File Integrity & Threat Monitoring System

A Python-based cybersecurity project designed to detect unauthorized file modifications, missing files and predefined suspicious file signatures.

Overview

FileGuard is a lightweight security monitoring prototype developed to demonstrate fundamental file integrity monitoring and basic threat detection techniques.

The system monitors a designated directory, establishes SHA-256 file hash baselines, detects changes and records security events in JSON Lines (JSONL) format.

Key Features

* SHA-256 Integrity Monitoring: Detects unauthorized file modifications through hash comparison.
* Signature-Based Detection: Scans files for predefined suspicious text patterns.
* Missing File Detection: Identifies monitored files that have been deleted or become unavailable.
* Security Audit Logging: Records detection events and timestamps in JSONL format.

Technology Stack

* Python 3
* hashlib
* JSON
* pathlib
* Windows 11

How It Works

1. Create a SHA-256 baseline of monitored files.
2. Recalculate file hashes during verification.
3. Compare current hashes against the original baseline.
4. Scan test files for predefined suspicious signatures.
5. Detect missing files.
6. Record security events in an audit log.

Test Scenarios

Test	Description	Expected Result
TC01	Original file remains unchanged	CLEAN
TC02	Monitored file is modified	ALERT
TC03	Predefined test signature is found	ALERT
TC04	Monitored file is missing	ALERT

Installation and Usage

Requirements: Python 3.

Clone the repository:

git clone YOUR_REPOSITORY_URL
cd FileGuard

Run the application:

python fileguard.py

Follow the interactive menu to create baselines, verify file integrity, scan test files and inspect audit logs.

Project Limitations

* Signature detection currently uses a predefined text pattern.
* The prototype does not perform real malware analysis.
* It does not provide continuous real-time monitoring.
* Local baseline files and audit logs are not protected against tampering by privileged users.

Future Improvements

* Real-time filesystem monitoring.
* Web-based security dashboard.
* Multiple configurable detection signatures.
* Secure baseline and audit log storage.
* Alert notifications and threat reporting.

Disclaimer

This project is an educational cybersecurity prototype. All tests use harmless sample files in a controlled environment. It is not intended to replace enterprise antivirus or endpoint detection and response solutions.