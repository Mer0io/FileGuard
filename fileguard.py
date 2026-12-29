from pathlib import Path
import hashlib
import json
from datetime import datetime, timezone

ROOT = Path(__file__).resolve().parent
MONITORED = ROOT / "monitored"
BASELINE = ROOT / "baseline.json"
LOG_DIR = ROOT / "logs"
AUDIT_LOG = LOG_DIR / "audit_log.jsonl"
SIGNATURE = "TEST_SIGNATURE"

def timestamp():
    return datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")

def sha256_file(path):
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()

def log_event(event, filename="", status="", details=""):
    LOG_DIR.mkdir(exist_ok=True)
    record = {
        "timestamp": timestamp(),
        "event": event,
        "filename": filename,
        "status": status,
        "details": details
    }
    with AUDIT_LOG.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=False) + "\n")

def create_baseline():
    entries = {}
    for path in sorted(MONITORED.iterdir()):
        if path.is_file():
            entries[path.name] = sha256_file(path)
    BASELINE.write_text(json.dumps(entries, indent=2), encoding="utf-8")
    log_event("BASELINE_CREATED", "", "SUCCESS", f"{len(entries)} file(s) fingerprinted")
    print(f"\nBaseline created: {len(entries)} file(s)")
    for name, digest in entries.items():
        print(f"  {name}: {digest}")
    print(f"Saved to: {BASELINE.name}")

def verify_integrity():
    if not BASELINE.exists():
        print("\nNo baseline found. Create a baseline first.")
        return
    entries = json.loads(BASELINE.read_text(encoding="utf-8"))
    print("\nINTEGRITY VERIFICATION")
    if not entries:
        print("Baseline is empty.")
    for name, expected_hash in entries.items():
        path = MONITORED / name
        if not path.exists():
            result = "MISSING"
            detail = "File listed in baseline is not present"
            print(f"[ALERT] {name}: MISSING")
        else:
            observed_hash = sha256_file(path)
            if observed_hash == expected_hash:
                result = "CLEAN"
                detail = "SHA-256 matches baseline"
                print(f"[OK]    {name}: CLEAN (hash matches)")
            else:
                result = "MODIFIED"
                detail = "SHA-256 does not match baseline"
                print(f"[ALERT] {name}: MODIFIED (hash mismatch)")
        log_event(f"FILE_{result}", name, result, detail)

def scan_signatures():
    print("\nSIGNATURE SCAN")
    candidates = sorted(p for p in (ROOT / "test_files").iterdir() if p.is_file())
    if not candidates:
        print("No test files found.")
        return
    for path in candidates:
        try:
            content = path.read_text(encoding="utf-8", errors="replace")
        except OSError as exc:
            print(f"[ERROR] {path.name}: {exc}")
            log_event("SIGNATURE_SCAN_ERROR", path.name, "ERROR", str(exc))
            continue
        if SIGNATURE in content:
            print(f"[ALERT] {path.name}: TEST_SIGNATURE detected")
            log_event("SIGNATURE_DETECTED", path.name, "ALERT", SIGNATURE)
        else:
            print(f"[OK]    {path.name}: no test signature")
            log_event("SIGNATURE_SCAN_CLEAN", path.name, "CLEAN", "No test signature found")

def show_log():
    if not AUDIT_LOG.exists():
        print("\nNo audit log yet. Run a test first.")
        return
    print("\nAUDIT LOG (latest 20 events)")
    lines = AUDIT_LOG.read_text(encoding="utf-8").splitlines()
    for line in lines[-20:]:
        try:
            item = json.loads(line)
            print(f"{item['timestamp']} | {item['event']} | {item['filename']} | {item['status']}")
        except json.JSONDecodeError:
            print(f"[INVALID LOG LINE] {line}")

def main():
    MONITORED.mkdir(exist_ok=True)
    LOG_DIR.mkdir(exist_ok=True)
    while True:
        print("\n" + "=" * 54)
        print(" FILEGUARD - DIGITAL FILE INTEGRITY MONITOR")
        print("=" * 54)
        print("1. Create / replace SHA-256 baseline")
        print("2. Verify monitored files against baseline")
        print("3. Scan harmless test files for TEST_SIGNATURE")
        print("4. View audit log")
        print("5. Exit")
        choice = input("\nChoose an option (1-5): ").strip()
        if choice == "1":
            create_baseline()
        elif choice == "2":
            verify_integrity()
        elif choice == "3":
            scan_signatures()
        elif choice == "4":
            show_log()
        elif choice == "5":
            print("Exiting FileGuard.")
            break
        else:
            print("Invalid choice. Enter a number from 1 to 5.")

if __name__ == "__main__":
    main()
