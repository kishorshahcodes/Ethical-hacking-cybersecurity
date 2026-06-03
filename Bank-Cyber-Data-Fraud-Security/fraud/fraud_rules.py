
def check_rules(transaction):
    flags = []
    if transaction["amount"] > 10000:
        flags.append("HIGH_AMOUNT")
    if transaction.get("country") == "UNKNOWN":
        flags.append("UNKNOWN_LOCATION")
    return flags
