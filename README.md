# Education FP&A | Python Financial Model
A reproducible portfolio case for a fictional Indian multi-centre coaching business. FY24–26 are simulated historical periods; FY27–31 are forecasts. All monetary amounts are INR lakh. No confidential or audited company data is used.

## Run
Python 3.9+; no third-party dependencies.

```bash
python main.py
python -m unittest -v
```

Edit `assumptions.py` to change business drivers. `financial_model.py` calculates integrated statements; `valuation.py` calculates DCF and sensitivity; `main.py` exports CSV files for Excel or Power BI. `test_model.py` checks reconciliation and valuation behaviour.

## Methodology
Revenue = centres × enrolment per centre × annual fee × (1 − discount). Operating expenses use revenue ratios and centre rent. Working capital uses collection/payment days and deferred revenue. Capex includes expansion and maintenance; depreciation and interest use opening balances. Equity accumulates retained earnings. No dividends or new equity are assumed. FCFF uses unlevered cash taxes. DCF uses FY26 closing cash and debt and year-end discounting. Upside/downside vary forecast enrolment and pricing only. Expenses and capex are positive magnitudes; investing cash flow is negative.

## Limitations
Annual model, simplified tax and working capital assumptions, no financing plug or capacity constraint. Negative cash, if present, indicates a funding gap. No monthly budget, centre-level reporting, SQL database or Power BI dashboard is included. Outputs are illustrative, not investment advice.
