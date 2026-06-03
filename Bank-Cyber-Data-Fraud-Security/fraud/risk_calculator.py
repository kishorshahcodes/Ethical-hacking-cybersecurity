
def risk_score(amount, location_risk):
    return min(100, amount/100 + location_risk)
