"""Interactive portfolio dashboard using the original model exports."""
from pathlib import Path
import pandas as pd
import streamlit as st
from generate_datasets import generate

st.set_page_config(page_title="Financial Modelling Studio", layout="wide", initial_sidebar_state="expanded")
st.title("Financial Modelling Studio")
st.sidebar.caption("Shah Faisal | Finance & Analytics | Portfolio demonstration")
st.sidebar.markdown("[Source code](https://github.com/faesalshah-cloud/Financial_Modelling)")
st.sidebar.info("Synthetic data only. Not financial advice or a production client system.")
st.caption("Illustrative synthetic data • INR lakh for corporate models; INR crore for infrastructure.")
ROOT = Path(__file__).resolve().parent
@st.cache_data(max_entries=1, show_spinner='Preparing financial datasets...')
def load():
    sectors = generate()
    return {s: {p.stem: pd.read_csv(p) for p in (ROOT/'datasets'/s).glob('*.csv')} for s in sectors}

data = load()
sector = st.sidebar.selectbox("Industry", list(data), format_func=lambda s:s.replace('_',' ').title())
tables = data[sector]
df = tables['financial_statements']
scenario = st.sidebar.selectbox("Scenario", ['base','upside','downside'])
view = df[df.scenario == scenario].copy()
unit = 'INR crore' if sector == 'infrastructure' else 'INR lakh'
st.subheader(f"{sector.replace('_',' ').title()} | {scenario.title()}")
st.caption(unit)
cols = st.columns(3)
for col, key, label in zip(cols, ['revenue','ebitda','net_income'], ['Final year revenue','Final year EBITDA','Final year net profit']):
    col.metric(label, f"{view[key].iloc[-1]:,.2f}")
st.line_chart(view.set_index('year')[['revenue','ebitda','net_income']])
st.subheader("Cash flow and debt")
st.line_chart(view.set_index('year')[[c for c in ['cfo','cash','debt','fcff','project_cash_flow'] if c in view]])
st.subheader("Revenue across scenarios")
st.line_chart(df.pivot(index='year', columns='scenario', values='revenue'))
if sector == 'infrastructure':
    st.subheader("Debt service coverage ratio")
    st.line_chart(view.set_index('year')['dscr'].dropna())
    summary = tables['scenario_summary'].copy()
    for c in ['project_irr','equity_irr']:
        summary[c] = summary[c]*100
    summary = summary.rename(columns={'project_irr':'project_irr_pct','equity_irr':'equity_irr_pct'})
else:
    summary = tables['valuations']
st.subheader("Investment appraisal")
st.dataframe(summary, hide_index=True)
st.subheader("Sensitivity analysis")
sens = tables['sensitivity']
if 'scenario' in sens:
    sens = sens[sens.scenario == scenario] if sector != 'infrastructure' else sens
if sector == 'infrastructure':
    st.caption("Traffic and construction cost sensitivity uses base-case financing assumptions.")
    matrix = sens.pivot(index='traffic_multiplier',columns='cost_multiplier',values='project_npv')
else:
    st.caption("Education sensitivity uses the base scenario only." if sector == 'education' else "DCF equity value by WACC and terminal growth.")
    matrix = sens.pivot(index='wacc',columns='terminal_growth',values='equity_value') if {'wacc','terminal_growth','equity_value'}.issubset(sens.columns) else sens
st.dataframe(matrix)
st.subheader("Financial statements and operating KPIs")
st.dataframe(view, hide_index=True)
for name, table in tables.items():
    st.download_button(f"Download {name.replace('_',' ')}", table.to_csv(index=False), f"{sector}_{name}.csv", "text/csv", key=name)
