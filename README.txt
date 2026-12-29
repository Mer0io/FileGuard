FILEGUARD - LAB PROTOTYPE
=========================

Purpose
-------
A safe educational prototype that demonstrates:
1. SHA-256 file integrity monitoring.
2. Detection of a harmless literal test string: TEST_SIGNATURE.
3. Timestamped JSON Lines (JSONL) audit logging.

Requirements
------------
- Windows 10/11
- Python 3.9 or newer
- No third-party Python packages required
- Internet connection is not required after Python is installed

Important safety note
---------------------
This project does NOT detect real malware. TEST_SIGNATURE is a harmless
demonstration string. Use only this supplied lab folder and files.
The program checks files in the local monitored folder and scans the
supplied test_files folder only.

Start
-----
Double-click RUN_FILEGUARD.bat.

Reset for another practice run
------------------------------
Double-click RESET_LAB.bat. This restores the original monitored files
and removes the baseline. It does not delete your audit log.
