"""DCF as of FY26 year-end, with WACC / terminal growth sensitivity."""
from assumptions import DRIVERS


def dcf(rows, wacc=DRIVERS['wacc'][3], growth=DRIVERS['growth'][3]):
    if not 0 <= growth < wacc:
        raise ValueError('Require 0 <= growth < WACC')
    flows = [r['fcff'] for r in rows[3:]]
    pv = sum(f/(1+wacc)**i for i,f in enumerate(flows,1))
    terminal = flows[-1]*(1+growth)/(wacc-growth)
    pv_terminal = terminal/(1+wacc)**len(flows)
    ev = pv+pv_terminal
    return dict(wacc=wacc, growth=growth, pv_forecast=pv, pv_terminal=pv_terminal,
                enterprise_value=ev, equity_value=ev+rows[2]['cash']-rows[2]['debt'])


def sensitivity(rows):
    return [dcf(rows,w,g) for w in (.11,.12,.13,.14,.15) for g in (.02,.03,.04,.05,.06)]
