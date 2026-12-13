"""B2B subscription software: illustrative Indian business. Financial amounts in INR lakh; unit prices in INR. Synthetic data, not investment advice."""
SECTOR='saas'
SCALE=2500
GROWTH=0.22
CAPEX_UNIT=0.015
OPEN_PPE=150
AR_DAYS=20
INV_DAYS=0
AP_DAYS=20

def operations(scale,volume,price,inflation):
    opening = scale
    churn = min(.30,.10/volume)
    new = opening*.30*volume
    closing = opening*(1-churn)+new
    average = (opening+closing)/2
    arpu = 3200*price
    revenue = average*arpu*12/1e5
    direct = revenue*.18
    fixed = 420*inflation+new*18000*inflation/1e5
    return revenue,direct,fixed,dict(opening_subscribers=opening,closing_subscribers=closing,churn=churn,mrr=closing*arpu/1e5,arr=closing*arpu*12/1e5)

import csv
from pathlib import Path
SCENARIOS = {"base":(1,1),"upside":(1.10,1.04),"downside":(.85,.96)}

def model(scenario):
    cash,ppe,ar,inventory,ap,debt = 200,OPEN_PPE,0,0,0,OPEN_PPE*.35
    equity = cash+ppe-debt
    previous_scale = SCALE
    rows=[]
    for i,year in enumerate(range(2024,2032)):
        volume,price = SCENARIOS[scenario] if i>=3 else (1,1)
        scale = round(SCALE*(1+GROWTH)**i)
        if SECTOR == 'saas' and rows: scale=rows[-1]['closing_subscribers']
        revenue,direct,fixed,kpis = operations(scale,volume,price*1.04**i,1.045**i)
        ebitda=revenue-direct-fixed
        dep=ppe*.10
        ebit=ebitda-dep
        interest=debt*.09
        tax=max(0,ebit-interest)*.25
        ni=ebit-interest-tax
        new_ar=revenue*AR_DAYS/365
        new_inv=direct*INV_DAYS/365
        new_ap=direct*AP_DAYS/365
        delta=(new_ar+new_inv-new_ap)-(ar+inventory-ap)
        cfo=ni+dep-delta
        capex=max(0,scale-previous_scale)*CAPEX_UNIT+revenue*.025
        repayment=min(debt,OPEN_PPE*.035)
        draw=capex*.30
        # Revolving credit covers a minimum cash reserve; interest begins next year.
        draw+=max(0,50-(cash+cfo-capex+draw-repayment))
        financing=draw-repayment
        movement=cfo-capex+financing
        opening_cash=cash
        cash+=movement; ppe+=capex-dep; debt+=financing; equity+=ni
        ar,inventory,ap=new_ar,new_inv,new_ap
        assets=cash+ppe+ar+inventory
        le=ap+debt+equity
        fcff=ebit-max(0,ebit)*.25+dep-delta-capex
        rows.append(dict(year=year,period='synthetic history' if i<3 else 'forecast',scenario=scenario,revenue=revenue,direct_cost=direct,fixed_cost=fixed,ebitda=ebitda,ebitda_margin=ebitda/revenue,depreciation=dep,ebit=ebit,interest=interest,tax=tax,net_income=ni,opening_cash=opening_cash,cash=cash,ppe=ppe,receivables=ar,inventory=inventory,payables=ap,debt=debt,equity=equity,assets=assets,liabilities_equity=le,balance_check=assets-le,delta_nwc=delta,cfo=cfo,capex=capex,investing=-capex,debt_draw=draw,debt_repayment=repayment,financing=financing,cash_movement=movement,fcff=fcff,**kpis))
        previous_scale=scale
    return rows

def valuation(rows,wacc=.12,g=.04):
    if not 0<=g<wacc: raise ValueError('Require 0 <= growth < WACC')
    flows=[r['fcff'] for r in rows[3:]]
    terminal=flows[-1]*(1+g)/(wacc-g)
    ev=sum(f/(1+wacc)**t for t,f in enumerate(flows,1))+terminal/(1+wacc)**len(flows)
    return dict(wacc=wacc,terminal_growth=g,enterprise_value=ev,equity_value=ev+rows[2]['cash']-rows[2]['debt'])

def validate(rows):
    for r in rows:
        assert abs(r['balance_check'])<1e-7
        assert abs(r['cash']-r['opening_cash']-r['cash_movement'])<1e-7
        assert abs(r['cfo']+r['investing']+r['financing']-r['cash_movement'])<1e-7
        assert r['cash']>=49.999 and r['debt']>=0

def export(path,rows):
    with path.open('w',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)

def main():
    out=Path(__file__).resolve().parent/'outputs'/SECTOR;out.mkdir(parents=True,exist_ok=True)
    statements=[]; valuations=[]; sensitivity=[]
    for scenario in SCENARIOS:
        rows=model(scenario);validate(rows);statements.extend(rows)
        valuations.append(dict(scenario=scenario,**valuation(rows)))
        for w in (.10,.11,.12,.13,.14):
            for g in (.02,.03,.04,.05,.06): sensitivity.append(dict(scenario=scenario,**valuation(rows,w,g)))
    assert all(statements[i]['revenue']==statements[i+8]['revenue']==statements[i+16]['revenue'] for i in range(3))
    export(out/'financial_statements.csv',statements);export(out/'valuations.csv',valuations);export(out/'sensitivity.csv',sensitivity)
    print(SECTOR, 'validated',len(statements),'annual rows;',len(sensitivity),'DCF cases')

if __name__=='__main__': main()
