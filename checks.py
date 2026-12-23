import re
from email.utils import parseaddr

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

def get_domain(value):
    address = parseaddr(value)[1]
    if address == "":
        return ""
    domain = address.split("@")[-1].lower()
    return ".".join(domain.split(".")[-2:])

def check_sender_mismatch(email_data):
    points = 0
    reasons = []

    from_domain = get_domain(email_data["from"])
    reply_to_domain = get_domain(email_data["reply_to"])
    return_path_domain = get_domain(email_data["return_path"])
    
    if reply_to_domain != "" and reply_to_domain != from_domain:
        points += 2
        reasons.append("Reply-To domain does not match From domain")

    if return_path_domain != "" and return_path_domain != from_domain:
        points += 1
        reasons.append("Return-Path domain does not match From domain")

    return points, reasons