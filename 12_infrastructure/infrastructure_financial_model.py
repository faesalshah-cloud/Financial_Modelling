"""Illustrative Indian BOT highway project finance. Monetary amounts: INR crore."""
import csv
from pathlib import Path

SCENARIOS = {'base': (1,1,.05,.095), 'upside': (1.15,.95,.06,.085), 'downside': (.8,1.2,.03,.115)}

def npv(rate, flows):
    return sum(v/(1+rate)**i for i,v in enumerate(flows))

def irr(flows):
    lo, hi = -.95, 5
    if npv(lo,flows)*npv(hi,flows)>0: return None
    for _ in range(150):
        mid=(lo+hi)/2
        if npv(mid,flows)>0: lo=mid
        else: hi=mid
    return (lo+hi)/2

def model(scenario='base', traffic_override=None, cost_override=None):
    traffic, cost, growth, rate = SCENARIOS[scenario]
    if traffic_override is not None: traffic=traffic_override
    if cost_override is not None: cost=cost_override
    debt=asset=cash=equity=0.; rows=[]; project=[]; investor=[]
    for year in range(1,29):
        opening_cash, opening_debt, opening_asset = cash,debt,asset
        capex=idc=draw=contribution=principal=interest=revenue=opex=dep=tax=distribution=0.
        vehicles=toll=0.
        if year<=3:
            capex=1500*cost*(.25,.45,.30)[year-1]
            # Interest on opening debt and half-year new borrowing, including funded IDC.
            idc=rate*(debt+.5*.7*capex)/(1-.5*.7*rate)
            draw=.7*(capex+idc); contribution=.3*(capex+idc)
            asset+=capex+idc; debt+=draw; equity+=contribution
            project.append(-capex); investor.append(-contribution)
            cfads=0.; dscr=None; unlevered_tax=0.
            if year==3: annual_dep=asset/25; annual_principal=debt/15
        else:
            t=year-4; vehicles=22000*traffic*(1+growth)**t; toll=180*1.04**t
            revenue=vehicles*365*toll/1e7
            opex=22*1.05**t+.12*revenue+(35*1.05**t if (t+1)%5==0 else 0)
            dep=annual_dep if year<28 else asset; asset-=dep
            interest=debt*rate; principal=min(debt,annual_principal) if t<15 else 0.; debt-=principal
            tax=max(0,revenue-opex-dep-interest)*.2517
            unlevered_tax=max(0,revenue-opex-dep)*.2517
            cfads=revenue-opex-tax; service=interest+principal
            dscr=cfads/service if service>1e-8 else None
            residual=cfads-service
            # Sponsor covers shortfalls; all positive residual cash distributed.
            contribution=max(0,-residual); distribution=max(0,residual)
            equity+=contribution+revenue-opex-dep-interest-tax-distribution
            project.append(revenue-opex-unlevered_tax); investor.append(distribution-contribution)
        ebitda=revenue-opex; profit=ebitda-dep-interest-tax
        cfo=profit+dep; cfi=-capex-idc; cff=draw+contribution-principal-distribution
        cash+=cfo+cfi+cff
        assert abs(asset+cash-debt-equity)<1e-7, (scenario,year,'balance sheet')
        assert abs(debt-opening_debt-draw+principal)<1e-7
        assert abs(asset-opening_asset-capex-idc+dep)<1e-7
        assert abs(cash-opening_cash-cfo-cfi-cff)<1e-7
        rows.append(dict(scenario=scenario,year=year,phase='construction' if year<=3 else 'operation',daily_vehicles=vehicles,toll_inr=toll,revenue=revenue,opex=opex,ebitda=ebitda,depreciation=dep,interest=interest,tax=tax,net_income=profit,capex=capex,idc=idc,debt_draw=draw,principal=principal,equity_injection=contribution,distribution=distribution,cfads=cfads,dscr=dscr,cfo=cfo,cfi=cfi,cff=cff,cash=cash,net_fixed_assets=asset,debt=debt,equity=equity,project_cash_flow=project[-1],equity_cash_flow=investor[-1]))
    assert abs(debt)<1e-7 and abs(asset)<1e-7
    ratios=[r['dscr'] for r in rows if r['dscr'] is not None]
    summary=dict(scenario=scenario,project_irr=irr([0]+project),equity_irr=irr([0]+investor),project_npv=npv(.11,[0]+project),equity_npv=npv(.15,[0]+investor),minimum_dscr=min(ratios),average_dscr=sum(ratios)/len(ratios),years_below_1_2=sum(x<1.2 for x in ratios),total_construction_cost=sum(r['capex']+r['idc'] for r in rows),operating_equity_support=sum(r['equity_injection'] for r in rows[3:]))
    return rows,summary

def write_csv(path,rows):
    with path.open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)

def main():
    out=Path(__file__).resolve().parent/'outputs'; out.mkdir(exist_ok=True)
    records=[]; summaries=[]
    for scenario in SCENARIOS:
        rows,summary=model(scenario); records.extend(rows); summaries.append(summary); print(summary)
    sensitivity=[]
    for traffic in (.8,.9,1,1.1,1.2):
        for cost in (.9,1,1.1,1.2,1.3):
            _,s=model('base',traffic,cost); sensitivity.append(dict(traffic_multiplier=traffic,cost_multiplier=cost,**s))
    write_csv(out/'financial_statements.csv',records); write_csv(out/'scenario_summary.csv',summaries); write_csv(out/'sensitivity.csv',sensitivity)
    print('All accounting checks passed.')

if __name__=='__main__': main()