from checks import get_result, check_authentication, get_domain, check_sender_mismatch, check_language, check_links, check_attachments
from scoring import score_email

# get_result tests
def test_get_result_finds_value():
    text = "spf=pass; dkim=fail"
    assert get_result(text, "dkim") == "fail"

def test_get_result_returns_missing():
    text = "spf=pass"
    result = get_result(text, "dmarc")
    assert result == "missing"

def test_get_result_does_not_read_arc_inside_dmarc():
    text = "dmarc=fail"
    result = get_result(text, "arc")
    assert result == "missing"


# check_authentication tests
def test_check_authentication_all_fail_totals_7():
    email = {"authentication_results": "spf=fail; dkim=fail; dmarc=fail"}
    points, reasons = check_authentication(email)
    assert points == 7
    assert len(reasons) == 3

def test_check_authentication_soft_fail_alone_is_1():
    email = {"authentication_results": "spf=softfail; dkim=pass; dmarc=pass"}
    points, reasons = check_authentication(email)
    assert points == 1

def test_check_authentication_missing_dmarc_adds_nothing():
    email = {"authentication_results": "spf=pass; dkim=pass"}
    points, reasons = check_authentication(email)
    assert points == 0
    assert reasons == []


# get_domain test
def test_get_domain_strip_display_name_brackets():
    text = "Shop <office@shop.test>"
    result = get_domain(text)
    assert result == "shop.test"

def test_get_domain_trim_subdomain():
    text = "<bounce@mail.shop.test>"
    result = get_domain(text)
    assert result == "shop.test"


# check_sender_mismatch tests
