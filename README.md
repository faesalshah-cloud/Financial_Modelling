# Financial Modelling & FP&A Portfolio (Python)

**Shah Faisal | Finance & Analytics**

A portfolio of **12 synthetic, Indian-market financial models** across education, tourism, FMCG, retail, fast fashion, e-commerce, HoReCa, manufacturing, logistics, SaaS, healthcare and infrastructure, plus a customer churn prediction and retention analytics case study. Financial projects are designed as reproducible case studies, **not audited business data or investment recommendations**.

## Sector projects

| Sector | Python source | Key drivers |
|---|---|---|
| Education | [Existing education model](main.py) | Centres, enrolments, fees, working capital |
| Tourism | [Tourism model](02_tourism/tourism_financial_model.py) | Tour bookings, peak/off-peak packages |
| FMCG | [FMCG model](03_fmcg/fmcg_financial_model.py) | Unit sales, distribution and inventory |
| Retail | [Retail model](04_retail/retail_financial_model.py) | Store productivity and basket sales |
| Fast fashion | [Fast fashion model](05_fast_fashion/fast_fashion_financial_model.py) | Sell-through, markdowns, clearance |
| E-commerce | [E-commerce model](06_ecommerce/ecommerce_financial_model.py) | Orders, returns and CAC |
| HoReCa | [Hospitality model](07_horeca/horeca_financial_model.py) | Occupancy, ADR, RevPAR, food sales |
| Manufacturing | [Manufacturing model](08_manufacturing/manufacturing_financial_model.py) | Capacity, utilisation, unit costs |
| Logistics | [Logistics model](09_logistics/logistics_financial_model.py) | Fleet and delivery economics |
| SaaS | [SaaS model](10_saas/saas_financial_model.py) | Churn, MRR and ARR |
| Healthcare | [Healthcare model](11_healthcare/healthcare_financial_model.py) | Bed occupancy, inpatient/outpatient revenue |
| Infrastructure | [BOT toll road model](12_infrastructure/infrastructure_financial_model.py) | Construction, traffic, debt service, IRR/DSCR |
| Customer analytics | [Churn prediction and retention project](customer_churn/README.md) | Churn classification, risk segmentation and retention programmes |

## Run a sector model

The standalone sector scripts use Python 3.9+ and the Python standard library. The interactive dashboard and data-generation workflow use the packages in `requirements.txt`.

```bash
python 02_tourism/tourism_financial_model.py
python 12_infrastructure/infrastructure_financial_model.py
python -m unittest discover -s 12_infrastructure -v
```

Each sector script writes its computed CSV outputs into its own folder. All financial-model figures are indicative and synthetic. The twelve industry models share a financial statement and DCF framework with sector-specific operating economics; the infrastructure case uses a project-finance structure.

## Customer churn analytics

See [Customer Churn Prediction & Retention Analytics](customer_churn/README.md) for setup, methodology, evaluation, retention programmes and responsible-use limitations.

Launch the local interactive retention dashboard from the repository root:

```bash
python -m pip install -r requirements.txt
streamlit run customer_churn/dashboard.py
```

Upload an authorised churn CSV to explore model performance, customer risk bands, churn segments, recommended human-reviewed actions and scenario-based retention economics. Customer-level records are processed locally and are not committed to this public repository.

---

## Education model details (existing project)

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

## Interactive dashboard and automated validation

Run locally with Python 3.11:

```bash
python -m pip install -r requirements.txt
python generate_datasets.py
python -m unittest discover -s tests -v
streamlit run app.py
```

Select an industry and scenario to explore financial statements, cash flow, valuations and sensitivity. Infrastructure uses INR crore; other sectors use INR lakh. All data are synthetic. The generator collects 36 CSV files in datasets/; GitHub Actions publishes them as a downloadable workflow artifact after successful validation. Original model files are unchanged. For Streamlit Community Cloud, select this repository, main branch and app.py.

## Live dashboard

[![Launch Streamlit dashboard](https://img.shields.io/badge/Streamlit-Launch%20dashboard-FF4B4B?logo=streamlit&logoColor=white)](https://shah-financial-modelling.streamlit.app/)

[Open Financial Modelling Studio](https://shah-financial-modelling.streamlit.app/) — public synthetic-data demonstration. Deployment confirmed by the portfolio owner; independent browser verification pending.

### Explore the finance analytics portfolio

| Application | Live demo | Source |
|---|---|---|
| Financial Modelling Studio (this project) | [Launch](https://shah-financial-modelling.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Financial_Modelling) |
| FP&A Analytics Studio | [Launch](https://shah-fpna-analytics.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/FPNA_Analytics) |
| Finance Process Intelligence | [Launch](https://shah-finance-process.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Finance_Process_Analytics) |
| Corporate Finance Studio | [Launch](https://shah-corporate-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Corporate_Finance) |
| AI Finance Intelligence | [Launch](https://shah-ai-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/AI_Finance_Automation) |
| Infrastructure Finance Studio | [Launch](https://shah-infrastructure-finance.streamlit.app/) | [GitHub](https://github.com/faesalshah-cloud/Infrastructure_Project_Finance) |

## Professional profile

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Shah%20Faisal-0A66C2?logo=linkedin)](https://www.linkedin.com/in/shahfaisal11/)

[Shah Faisal | Finance & Analytics](https://faesalshah-cloud.github.io/)
