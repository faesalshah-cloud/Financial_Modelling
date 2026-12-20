"""Create a simple chart showing the workbook's worksheet inventory."""
from pathlib import Path
from openpyxl import load_workbook
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
WORKBOOK = ROOT / "model" / "Himalaya_Heights_School_Financial_Model.xlsx"
OUTPUT = ROOT / "docs" / "worksheet_inventory.png"

def main():
    if not WORKBOOK.exists():
        raise FileNotFoundError(f"Workbook not found: {WORKBOOK}")
    wb = load_workbook(WORKBOOK, read_only=True, data_only=True)
    names = wb.sheetnames
    wb.close()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    fig, ax = plt.subplots(figsize=(10, max(5, len(names) * 0.35)))
    ax.barh(list(reversed(names)), list(reversed(range(1, len(names) + 1))))
    ax.set_title("Himalaya Heights School Model: Worksheet Inventory")
    ax.set_xlabel("Index")
    fig.tight_layout()
    fig.savefig(OUTPUT, dpi=160)
    print(f"Saved {OUTPUT}")

if __name__ == "__main__":
    main()
