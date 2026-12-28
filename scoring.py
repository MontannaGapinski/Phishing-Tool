from checks import check_authentication, check_sender_mismatch, check_language, check_links, check_attachments


def score_email(email_data):
    total_points = 0
    total_reasons = []

    breakdown = {}

    checks = {
        check_authentication: "Authentication",
        check_sender_mismatch: "Sender Mismatch",
        check_language: "Language",
        check_links: "Links",
        check_attachments: "Attachments"
    }

    for check_func, name in checks.items():
        points, reasons = check_func(email_data)
        total_points += points
        total_reasons.extend(reasons)
        breakdown[name] = points

    if total_points >= 8:
        risk_level = "High"
    elif total_points >= 2:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    final_result = {
        "filename" : email_data["filename"],
        "score" : total_points,
        "level" : risk_level,
        "reasons" : total_reasons,
        "breakdown" : breakdown
    }

    return final_result