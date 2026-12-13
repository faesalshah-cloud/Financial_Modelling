"""Driver-based integrated P&L, balance sheet and cash flow."""
from assumptions import YEARS, DRIVERS


def forecast(scenario='base'):
    factors = {'base': (1, 1), 'upside': (1.10, 1.03), 'downside': (.85, .97)}
    volume, price = factors[scenario]
    prior = dict(cash=200, receivables=70, ppe=500, payables=40,
                 deferred=100, debt=200, equity=430, centres=4)
    results = []
    for i, year in enumerate(YEARS):
        d = {k: v[i] for k, v in DRIVERS.items()}
        centres = int(d['centres'])
        students = round(centres*d['students_per_centre']*(volume if i>=3 else 1))
        revenue = students*d['fee']*(price if i>=3 else 1)*(1-d['discount'])
        faculty = revenue*d['faculty']; rent = centres*d['rent']
        marketing = revenue*d['marketing']; admin = revenue*d['admin']
        opex = faculty+rent+marketing+admin
        ebitda = revenue-opex
        depreciation = prior['ppe']*d['depreciation']
        ebit = ebitda-depreciation
        interest = prior['debt']*d['interest']
        tax = max(0,ebit-interest)*d['tax']
        net_income = ebit-interest-tax
        new = max(0,centres-prior['centres'])
        capex = new*d['expansion_capex']+revenue*d['maintenance']
        receivables = revenue*d['ar_days']/365
        payables = opex*d['ap_days']/365
        deferred = revenue*d['deferred']
        delta_nwc = (receivables-payables-deferred)-(prior['receivables']-prior['payables']-prior['deferred'])
        cfo = net_income+depreciation-delta_nwc
        draw = new*d['debt_draw']; repayment = min(prior['debt'],d['repayment'])
        financing = draw-repayment
        cash_movement = cfo-capex+financing
        cash = prior['cash']+cash_movement
        ppe = prior['ppe']+capex-depreciation
        debt = prior['debt']+financing
        equity = prior['equity']+net_income
        assets = cash+receivables+ppe
        liabilities_equity = payables+deferred+debt+equity
        fcff = ebit-max(0,ebit)*d['tax']+depreciation-delta_nwc-capex
        row = dict(year=year, period='simulated historical' if i<3 else 'forecast', scenario=scenario,
                   centres=centres, students=students, revenue=revenue, faculty=faculty, rent=rent,
                   marketing=marketing, admin=admin, ebitda=ebitda, ebitda_margin=ebitda/revenue,
                   depreciation=depreciation, ebit=ebit, interest=interest, tax=tax, net_income=net_income,
                   cash=cash, receivables=receivables, ppe=ppe, assets=assets, payables=payables,
                   deferred=deferred, debt=debt, equity=equity, liabilities_equity=liabilities_equity,
                   balance_check=assets-liabilities_equity, delta_nwc=delta_nwc, cfo=cfo, capex=capex,
                   investing=-capex, debt_draw=draw, debt_repayment=repayment, financing=financing,
                   cash_movement=cash_movement, fcff=fcff)
        results.append(row); prior=row
    return results
