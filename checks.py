import re

def get_result(text, method):
    pattern = rf"\b{method}=(\w+)"
    match = re.search(pattern, text, re.IGNORECASE)

    if match is None:
        return "missing"
    
    return match.group(1).lower()


def check_authentication(email_data):
    points = 0
    reasons = []

    text = email_data["authentication_results"]
    spf = get_result(text, "spf")
    dkim = get_result(text, "dkim")
    dmarc = get_result(text, "dmarc")

    if spf == "fail":
        points += 2
        reasons.append("SPF failed")
    elif spf == "softfail":
        points += 1
        reasons.append("SPF softfail")

    if dkim == "fail":
        points += 2
        reasons.append("DKIM failed")

    if dmarc == "fail":
        points += 3
        reasons.append("DMARC failed")

    return points, reasons
    
