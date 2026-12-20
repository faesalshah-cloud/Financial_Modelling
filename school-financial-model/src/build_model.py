"""Validate the expected worksheet structure of the school model workbook.

This is a validation helper, not the original workbook-generation script.
"""
from pathlib import Path
from openpyxl import load_workbook

WORKBOOK = Path(__file__).resolve().parents[1] / "model" / "Himalaya_Heights_School_Financial_Model.xlsx"
EXPECTED_SHEETS = {
    "Cover", "Dashboard", "Assumptions", "Enrolment", "Revenue", "Staffing",
    "Opex", "Capex", "WorkingCap", "Debt", "IS", "BS", "CF", "Ratios",
    "BranchPL", "DCF", "Scenarios", "Checks",
}

def validate_workbook(path: Path = WORKBOOK) -> None:
    if not path.exists():
        raise FileNotFoundError(
            f"Workbook not found: {path}. Add the original Excel workbook under model/."
        )
    workbook = load_workbook(path, read_only=True, data_only=False)
    actual = set(workbook.sheetnames)
    missing = sorted(EXPECTED_SHEETS - actual)
    extra = sorted(actual - EXPECTED_SHEETS)
    workbook.close()
    if missing:
        raise ValueError(f"Missing expected worksheets: {', '.join(missing)}")
    print(f"Workbook structure OK: {len(actual)} worksheets.")
    if extra:
        print("Additional worksheets:", ", ".join(extra))

if __name__ == "__main__":
    validate_workbook()
