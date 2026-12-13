"""Run all scenarios and export BI-ready CSV datasets."""
import csv
from pathlib import Path
from financial_model import forecast
from valuation import dcf, sensitivity


def export(path, rows):
    with path.open('w', newline='', encoding='utf-8') as f:
        writer=csv.DictWriter(f, fieldnames=list(rows[0])); writer.writeheader(); writer.writerows(rows)


def main():
    out=Path(__file__).parent/'outputs'; out.mkdir(exist_ok=True)
    statements=[]; valuations=[]
    for scenario in ('base','upside','downside'):
        rows=forecast(scenario)
        assert all(abs(r['balance_check'])<1e-8 for r in rows)
        statements.extend(rows); valuations.append(dict(scenario=scenario, **dcf(rows)))
        print(f"{scenario:9} FY31 revenue: {rows[-1]['revenue']:,.2f} lakh | equity value: {valuations[-1]['equity_value']:,.2f} lakh")
    export(out/'financial_statements.csv',statements)
    export(out/'valuations.csv',valuations)
    export(out/'sensitivity.csv',sensitivity(forecast()))

if __name__=='__main__': main()
