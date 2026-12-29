from pathlib import Path
import shutil

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "originals"
TARGET = ROOT / "monitored"

TARGET.mkdir(exist_ok=True)
for item in TARGET.iterdir():
    if item.is_file():
        item.unlink()
for item in SOURCE.iterdir():
    if item.is_file():
        shutil.copy2(item, TARGET / item.name)

baseline = ROOT / "baseline.json"
if baseline.exists():
    baseline.unlink()

print("Lab reset complete.")
print("Original monitored files have been restored.")
print("The old baseline was removed. Create a new baseline in FileGuard.")
