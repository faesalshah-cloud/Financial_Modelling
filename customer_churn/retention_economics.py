"""Transparent scenario calculator for customer retention economics."""
def calculate_retention_economics(
    eligible_customers: int,
    monthly_contribution: float,
    expected_save_uplift: float,
    retained_months: int,
    incentive_cost: float,
    contact_cost: float,
) -> dict:
    """Estimate scenario economics; uplift is an assumption, not a causal model output."""
    if eligible_customers < 0 or monthly_contribution < 0 or retained_months < 0:
        raise ValueError("Counts, contribution and months must be non-negative.")
    if not 0 <= expected_save_uplift <= 1:
        raise ValueError("Expected save uplift must be between 0 and 1.")
    if incentive_cost < 0 or contact_cost < 0:
        raise ValueError("Campaign costs must be non-negative.")
    expected_saves = eligible_customers * expected_save_uplift
    gross_retained_contribution = expected_saves * monthly_contribution * retained_months
    campaign_cost = eligible_customers * (incentive_cost + contact_cost)
    net_benefit = gross_retained_contribution - campaign_cost
    roi = net_benefit / campaign_cost if campaign_cost else None
    return {
        "eligible_customers": eligible_customers,
        "expected_saves": expected_saves,
        "gross_retained_contribution": gross_retained_contribution,
        "campaign_cost": campaign_cost,
        "net_benefit": net_benefit,
        "roi": roi,
    }


def recommend_action(customer: dict) -> str:
    """Rule-based prompts for human review, not automatic offer decisions."""
    contract = str(customer.get("Contract", "")).lower()
    tenure = float(customer.get("tenure", 999) or 0)
    charges = float(customer.get("MonthlyCharges", 0) or 0)
    tech = str(customer.get("TechSupport", "")).lower()
    security = str(customer.get("OnlineSecurity", "")).lower()
    if tenure <= 6:
        return "New-customer onboarding and early service check"
    if "month" in contract:
        return "Review plan fit and offer an optional term-plan comparison"
    if charges >= 90:
        return "Bill review and right-sized plan consultation"
    if tech == "no" or security == "no":
        return "Offer a relevant support or security walkthrough"
    return "Personalised service check-in; investigate recent experience"
