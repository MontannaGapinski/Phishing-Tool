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
def test_check_sender_mismatch_different_reply_to_domain_scores():
    email = {"from": "Shop <office@shop.test>",
            "reply_to": "collect@other-site.test",
            "return_path": "<office@shop.test>"}
    points, reasons = check_sender_mismatch(email)
    assert points == 2
    assert len(reasons) == 1

def test_check_sender_mistmatch_same_domain_different_address_does_not_score():
    email = {"from": "Marketing <marketing@shop.test",
            "reply_to": "office@shop.test",
            "return_path": "<marketing@shop.test>"}
    points, reasons = check_sender_mismatch(email)
    assert points == 0
    assert reasons == []

def test_check_sender_mistmatch_blank_reply_to_does_not_score():
    email = {"from": "Shop <office@shop.test>",
            "reply_to": "",
            "return_path": "<office@shop.test>"}
    points, reasons = check_sender_mismatch(email)
    assert points == 0


# check_language tests
def test_check_language_urgent_phrases_score():
    email = {"subject": "Urgent: Account locked",
            "body": "Hello, Please see the details below."}
    points, reasons = check_language(email)
    assert points == 2
    assert len(reasons) == 1


# check_links tests
def test_check_links_raw_IP_scores_3():
    email = {"from": "Shop <office@shop.test",
            "body": "Verify here: http://203.0.113.5/login"}
    points, reasons = check_links(email)
    assert points == 3

def test_check_links_same_domain_link_scores_0():
    email = {"from": "Shop <office@shop.test>",
            "body": "Check out our sale: http://shop.test/sale"}
    points, reasons = check_links(email)
    assert points == 0
    assert reasons == []


# check_attachments tests
def test_check_attachments_attachment_name_scores_3():
    email = {"attachments": ["Invoice.PDF.EXE"],
            "body": ""}
    points, reasons = check_attachments(email)
    assert points == 3

def test_check_attachments_body_mentions_risky_file():
    email = {"attachments": [],
            "body": "Please open invoice.exe now"}
    points, reasons = check_attachments(email)
    assert points == 3