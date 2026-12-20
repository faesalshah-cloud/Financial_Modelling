# Himalaya Heights School Financial Model

A five-year, multi-branch high-school financial model built around an Excel workbook and Python utilities.

## Project contents

- `model/Himalaya_Heights_School_Financial_Model.xlsx`: the core financial model workbook (not yet transferred in this commit).
- `src/build_model.py`: workbook structure validation utility included in this repository. It validates the expected worksheet set; it is not a workbook-generation engine.
- `src/make_summary_chart.py`: creates a visual worksheet inventory from the workbook.
- `requirements.txt`: Python dependencies.

## Workbook structure

The source workbook contains 18 worksheets:

`Cover`, `Dashboard`, `Assumptions`, `Enrolment`, `Revenue`, `Staffing`, `Opex`, `Capex`, `WorkingCap`, `Debt`, `IS`, `BS`, `CF`, `Ratios`, `BranchPL`, `DCF`, `Scenarios`, and `Checks`.

## Setup

Python 3.9+ is recommended.

```bash
python -m pip install -r requirements.txt
python src/build_model.py
python src/make_summary_chart.py
```

Run commands from this project directory. The validator expects the workbook at `model/Himalaya_Heights_School_Financial_Model.xlsx`.

## Important transfer note

This folder is the school project, separate from the existing coaching-centre education FP&A model in the repository root. The original workbook, original 70 KB build script, and original summary image were present in the supplied archive but are not included in this upload yet. The two Python files here are lightweight support utilities, not byte-for-byte copies of the original archive scripts.

All figures and assumptions should be treated as illustrative until independently reviewed. This project is not an audit, forecast assurance, or investment recommendation.
