import re
import ipaddress
from email.utils import parseaddr
from urllib.parse import urlparse


URGENT_PHRASES = ["urgent", "immediate action required", "immediately", "24 hours", "48 hours", "suspended", "locked", "eviction", "final notice"]
CREDENTIAL_PHRASES = ["password", "verify", "enter any information"]

RISKY_ATTACHMENTS = [".exe", ".scr", ".js", ".bat", ".cmd", ".rbs", ".ps1", ".jar", ".msi", ".docm", ".xlsm"]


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
    return return_main_domain(domain)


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


def find_phrases(text, phrases):
    found_phrases = []
    for phrase in phrases:
        if phrase in text:
            found_phrases.append(phrase)
    return found_phrases


def check_language(email_data):
    points = 0
    reasons = []

    text = (email_data["subject"] + " " + email_data["body"]).lower()
    urgent_found = find_phrases(text, URGENT_PHRASES)
    credential_found = find_phrases(text, CREDENTIAL_PHRASES)

    if urgent_found:
        points += 2
        reasons.append("Urgent phrases found: " + ", ".join(urgent_found))

    if credential_found:
        points += 2
        reasons.append("Credential phrases found: " + ", ".join(credential_found))

    return points, reasons


def is_ip(host):
    try:
        ipaddress.ip_address(host)
        return True
    except ValueError:
        return False


def return_main_domain(host):
    return ".".join(host.split(".")[-2:])


def check_links(email_data):
    points = 0
    reasons = []

    sender_domain = get_domain(email_data["from"])
    urls = re.findall(r"https?://\S+", email_data["body"])

    ip_found = False
    outside_domains = []

    for url in urls:
        url = url.rstrip(".,);>")
        host = urlparse(url).hostname

        if host is None:
            continue

        if is_ip(host):
            ip_found = True
        else:
            domain = get_domain(return_main_domain(host))
            if domain != sender_domain and domain not in outside_domains:
                outside_domains.append(domain)

    if ip_found:
        points += 3
        reasons.append("IP address found in URL")

    if outside_domains:
        points += min(len(outside_domains), 2)
        reasons.append("Outside domains found in URL: " + ", ".join(outside_domains))

    return points, reasons


def check_attachments(email_data):
    points = 0
    reasons = []
    risky_found = []

    for attachment in email_data["attachments"]:
        for risky_ext in RISKY_ATTACHMENTS:
            if attachment.lower().endswith(risky_ext):
                risky_found.append(attachment)

    extensions = "|".join(ext.lstrip(".") for ext in RISKY_ATTACHMENTS)
    names_in_body = re.findall(rf"[\w\-]+\.(?:{extensions})\b", email_data["body"], re.IGNORECASE)            

    for name in names_in_body:
        if name not in risky_found:
            risky_found.append(name)

    if risky_found:
        points += 3
        reasons.append("Risky attachments found: " + ", ".join(risky_found))

    return points, reasons