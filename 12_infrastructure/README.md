# Infrastructure Project Finance | Indian BOT Toll Road

A standalone Python 3 project modelling a fictional 100 km Indian toll highway over three construction and 25 operating years. All monetary amounts are INR crore unless otherwise labelled. Data are synthetic, not an actual concession or investment recommendation.

## Run

```bash
python infrastructure_financial_model.py
python -m unittest -v
```

No external dependencies. Outputs include 84 annual financial records, three scenario summaries and 25 traffic/cost sensitivity combinations. The script validates balance sheet, debt, fixed assets and cash flow roll-forwards for every simulated year.

## Methodology

Base construction cost 1,500 crore, phased 25/45/30%; 70% debt and 30% equity including capitalised construction interest. Interest on opening debt plus half-year draws during construction; equal annual principal repayments over 15 operating years. Initial daily traffic 22,000 vehicles, average toll INR 180, annual toll escalation 4%. Traffic growth 5% in base case. Operating costs include fixed, revenue-linked and five-year periodic maintenance. Straight-line concession asset amortisation over 25 years. Tax 25.17% on positive taxable income. Project NPV discounted at 11%, equity NPV at 15%, year-end cash flows. No terminal value at concession expiry. Positive residual cash distributed; sponsor equity covers shortfalls. DSCR = cash flow available for debt service / scheduled principal and interest.

## Findings

Base project IRR 10.94%, equity IRR 11.92%, minimum DSCR 0.56x. Additional operating equity support of INR 262.83 crore is required. This is a financing stress case, not a bankable proposal. Explore debt sculpting and revised leverage as extensions.

## Limitations

Annual periods, blended toll, deterministic traffic, no working capital, tax loss carryforwards, GST, DSRA, refinancing, concession-specific accounting or handback reserves. Project tax uses the same capitalised asset depreciation as the financed case, a simplifying assumption. Sponsor support is assumed available, not committed. IRR solver assumes conventional cash flow sign patterns; no claim of uniqueness for non-conventional flows. Cash flow classification is illustrative. Sensitivity holds other base assumptions constant.